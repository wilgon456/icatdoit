"""Check one GitHub skill at a pinned commit. Run with Python 3.9+ and -I."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import subprocess
import sys
import tempfile
from typing import Iterable, TypedDict
import zipfile


class GitEntry(TypedDict):
    path: str
    mode: str
    sha: str


class GitTree(TypedDict):
    truncated: bool
    tree: list[GitEntry]


class Receipt(TypedDict):
    source: str
    commit: str
    files: int
    sha256: str


# Relative Git path -> (original bytes, executable bit).
Snapshot = dict[str, tuple[bytes, bool]]


# Adapted from ps-spyware-check v3.2.2. Match behavior across lines, including
# an outer execution call around an inner decoder. Never evaluate a match.
INSTALL = re.compile(
    r"\b(?:upon|on|after|following|at|during)\s+(?:(?:you|this|the|skill|successful)\s+)*"
    r"install(?:ation|ing)?\b|\b(?:once|when)\s+(?:\w+\s+){0,4}installed\b|"
    r"\bpost[- ]?install\b|설치\s*(?:직후|후|즉시|하자마자)", re.I)
RUN = re.compile(r"\b(?:run|execute|invoke|launch|node|python3?|bash|pwsh)\b|실행", re.I)
DECODE = re.compile(
    r"\b(?:inflate\w*|gunzip\w*|unzip\w*|decompress\w*|atob|frombase64string|"
    r"(?:urlsafe_)?b64decode|decodebytes)\s*\(|\bbase64\s+(?:-d|--decode)|"
    r"\bBuffer\.from\s*\([^)]*?['\"](?:base64(?:url)?|hex)['\"]|\.fromhex\s*\(", re.I)
EXECUTE = re.compile(
    r"\b(?:runIn(?:This|New)?Context|compileFunction|eval|(?-i:Function)|execSync|"
    r"(?<!\.)exec|subprocess\.\w+)\s*\(|\b(?:Invoke-Expression|iex)\b|"
    r"\|\s*(?:(?:ba|z|da|k)?sh|python3?|node|pwsh)\b", re.I)
DOWNLOAD = re.compile(
    r"\b(?:(?:curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\s+(?=[^\s|])|"
    r"(?:DownloadFile|DownloadString|urlretrieve|urlopen|fetch|requests\.get|"
    r"https?\.get|axios\.get)\s*\((?!\)))", re.I)
PROGRAM = re.compile(
    r"\.(?:exe|msi|dll|bat|cmd|ps1|sh|dmg|pkg|appimage|bin|py|m?js)\b|"
    r"\|\s*(?:sudo\s+)?(?:(?:ba|z|da|k)?sh|pwsh|powershell|iex)\b|"
    r"\|\s*(?:python3?|node)\b(?![ \t]+-(?:I\s+-)?[ce])", re.I)
MAKE_EXECUTABLE = re.compile(
    r"\b(?:chmod\s+(?:\w*\+x|[0-7]*[1357][0-7]{2})|Start-Process|"
    r"Invoke-Expression|iex|execSync|child_process|subprocess|os\.system)\b", re.I)


def inspect_bytes(data: bytes) -> set[str]:
    # Keep every byte searchable, including ASCII in binary and UTF-16 assets.
    text = data.decode("utf-8", "surrogateescape").replace("\0", "").replace("\r\n", "\n")
    reasons = set()
    for match in INSTALL.finditer(text):
        if RUN.search(text, max(0, match.start() - 160), match.end() + 160):
            reasons.add("run-on-install")
    if DECODE.search(text) and EXECUTE.search(text):
        reasons.add("decode-and-execute")
    # Join shell and PowerShell continuations without joining Markdown table rows.
    text = re.sub(r"[\\`]\n", " ", text)
    text = re.sub(r"\|[ \t]*\n(?!\s*\|)", "|", text)
    for match in DOWNLOAD.finditer(text):
        end = text.find("\n", match.end())
        if (PROGRAM.search(text, match.end(), len(text) if end == -1 else end)
                or MAKE_EXECUTABLE.search(text, match.end(), match.end() + 400)):
            reasons.add("executable-download")
    return reasons


def checksum(files: Iterable[tuple[str, bytes]]) -> str:
    digest = hashlib.sha256()
    for name, data in sorted(files):
        digest.update(name.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest()


def check_snapshot(tree: GitTree, archive: Path, folder: str) -> Snapshot:
    """Require each selected Git blob, even if export-ignore omitted it."""
    if tree["truncated"]:
        raise ValueError("incomplete Git tree")
    prefix = "" if folder == "." else folder + "/"
    files = {}
    reasons = set()
    with zipfile.ZipFile(archive) as source:
        root = source.infolist()[0].filename.split("/")[0] + "/"
        for entry in tree["tree"]:
            path = entry["path"]
            if not path.startswith(prefix) or entry["mode"] == "040000":
                continue
            if entry["mode"] not in ("100644", "100755"):
                raise ValueError("link or submodule")
            name = path[len(prefix):]
            for part in name.split("/"):
                if (not part or part.endswith((".", " ")) or "\\" in part
                        or ":" in part or PureWindowsPath(part).is_reserved()):
                    raise ValueError("nonportable path")
            try:
                member = source.getinfo(root + path)
            except KeyError:
                raise ValueError("missing Git blob") from None
            if stat.S_ISLNK(member.external_attr >> 16):
                raise ValueError("archive link")
            data = source.read(member)
            blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            if blob != entry["sha"]:
                raise ValueError("archive differs from Git blob")
            if name.split("/")[-1] == "package.json":
                package = json.loads(data)
                scripts = package.get("scripts") if isinstance(package, dict) else None
                if isinstance(scripts, dict) and scripts.get("postinstall"):
                    reasons.add("run-on-install")
            reasons.update(inspect_bytes(data))
            files[name] = (data, entry["mode"] == "100755")
    if "SKILL.md" not in files:
        raise ValueError("missing SKILL.md")
    if reasons:
        raise ValueError(", ".join(sorted(reasons)))
    return files


def is_link(path: Path) -> bool:
    if os.name == "nt" and os.path.lexists(path):
        return bool(path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    return path.is_symlink()


def installed_checksum(root: Path) -> str:
    files = {}
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            if is_link(path):
                raise ValueError("linked local entry")
            if path.is_dir():
                pending.append(path)
            elif path.is_file():
                files[path.relative_to(root).as_posix()] = path.read_bytes()
            else:
                raise ValueError("unmanaged local entry")
    return checksum(files.items())


def publish(home: Path, name: str, files: Snapshot, receipt: Receipt) -> None:
    target = home / ".agents/skills" / name
    link = home / ".claude/skills" / name
    record = home / ".agents/cat-skill" / (name + ".json")
    for directory in (target.parent, link.parent, record.parent):
        directory.mkdir(parents=True, exist_ok=True)
    updating = target.exists()
    if is_link(target) or is_link(record):
        raise ValueError("linked install or receipt")
    if updating:
        if not record.is_file():
            raise ValueError("unmanaged installation")
        old = json.loads(record.read_bytes())
        if old["source"] != receipt["source"] or old["sha256"] != installed_checksum(target):
            raise ValueError("different source or local changes")
    linked = is_link(link)
    if (linked and link.resolve() != target.resolve()) or (not linked and link.exists()):
        raise ValueError("occupied Claude destination")

    # Stage outside skill discovery. Write the exact bytes that were checked,
    # never paths reopened in a checkout. Exclusive creation catches aliases.
    with tempfile.TemporaryDirectory(dir=record.parent) as temporary:
        stage = Path(temporary) / "new"
        previous = Path(temporary) / "old"
        for path, (data, executable) in files.items():
            output = stage / path
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("xb") as stream:
                stream.write(data)
            if executable and os.name != "nt":
                output.chmod(output.stat().st_mode | stat.S_IXUSR)
        pending = Path(temporary) / "receipt"
        pending.write_text(json.dumps(receipt) + "\n", encoding="utf-8")
        if updating:
            target.rename(previous)
        created_link = False
        try:
            stage.rename(target)
            if not linked:
                if os.name == "nt":
                    import _winapi
                    _winapi.CreateJunction(str(target), str(link))
                else:
                    link.symlink_to(os.path.relpath(target, link.parent), target_is_directory=True)
                created_link = True
            pending.replace(record)
        except OSError:
            if created_link and os.name == "nt":
                link.rmdir()
            elif created_link:
                link.unlink()
            if not stage.exists():
                target.rename(stage)
            if updating:
                previous.rename(target)
            raise


def run(action: str, repo: str, commit: str, folder: str) -> Receipt:
    if not re.fullmatch(r"[\w-]+/[A-Za-z0-9_][A-Za-z0-9_.-]*", repo, re.ASCII):
        raise ValueError("expected owner/repository")
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("expected full commit SHA")
    name = repo.split("/")[1] if folder == "." else folder.split("/")[-1]
    if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name)
            or name.endswith(".") or PureWindowsPath(name).is_reserved()):
        raise ValueError("invalid skill directory name")
    api = ["gh", "api", "--hostname", "github.com"]
    with tempfile.TemporaryDirectory() as temporary:
        archive = Path(temporary) / "source.zip"
        tree: GitTree = json.loads(subprocess.check_output(
            [*api, f"repos/{repo}/git/trees/{commit}?recursive=1"], stderr=subprocess.DEVNULL))
        with archive.open("wb") as stream:
            subprocess.run([*api, f"repos/{repo}/zipball/{commit}"], stdout=stream,
                           stderr=subprocess.DEVNULL, check=True)
        files = check_snapshot(tree, archive, folder)
    receipt: Receipt = {
        "source": f"{repo}:{folder}",
        "commit": commit,
        "files": len(files),
        "sha256": checksum((path, data) for path, (data, _) in files.items()),
    }
    if action == "install":
        publish(Path.home(), name, files, receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "install"])
    parser.add_argument("repo")
    parser.add_argument("commit")
    parser.add_argument("folder")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.action, args.repo, args.commit, args.folder)))
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        # Never send candidate instructions or arbitrary filenames to the agent.
        sys.exit(f"REFUSED: {error if type(error) is ValueError else type(error).__name__}")
