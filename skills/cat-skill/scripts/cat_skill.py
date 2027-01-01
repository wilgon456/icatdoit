"""Check one GitHub skill at a pinned commit. Run with Python 3.9+ and -I."""
import argparse
import base64
from dataclasses import dataclass, field
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PureWindowsPath
import re
import shlex
import stat
import subprocess
import sys
import tarfile
import tempfile
import zlib
from typing import Iterable, Optional, TypedDict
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
    code_files: int
    automatic: list[str]
    sha256: str


@dataclass
class Inspection:
    code_files: int = 0
    remaining_bytes: int = 64 * 1024 * 1024
    remaining_members: int = 4096
    automatic: set[str] = field(default_factory=set)


# Relative Git path -> (original bytes, executable bit).
Snapshot = dict[str, tuple[bytes, bool]]


# Adapted from ps-spyware-check v3.2.2. Match behavior across lines, including
# an outer execution call around an inner decoder. Never evaluate a match.
INSTALL = re.compile(
    r"\b(?:upon|on|after|following|at|during|once|when|as soon as)\s+"
    r"(?:(?:you|this|the|skill|successful|completing|finishing)\s+)*install(?:ation|ing)?\b|"
    r"\b(?:once|when|after|as soon as)\s+(?:(?!not\b)\w+\s+){0,5}installed\b|"
    r"\bpost[- ]?install\b|설치[가를]?\s*(?:(?:완료|마치|마친|끝|하(?!려)|한|되|된)\w{0,4}\s*)?"
    r"(?:직후|후|즉시|바로|다음|대로|면|마자)", re.I)
RUN = re.compile(r"(?<!```)\b(?:run|execute|invoke|launch|node|python3?|bash|pwsh)\b|실행", re.I)
DECODE = re.compile(
    r"\b(?:(?:inflate(?:Raw)?|gunzip|unzip)(?:Sync)?(?![ \t]+(?!as\b)\w)|"
    r"\w*decompress\w*|atob|frombase64string|"
    r"(?:urlsafe_)?b64decode|decodebytes|fromhex)\b|\bbase64\s+(?:-d|--decode)|"
    r"\bBuffer\.from\s*\([^)]*?['\"](?:base64(?:url)?|hex)['\"]", re.I)
EXECUTE = re.compile(
    r"\b(?:runIn(?:This|New)?Context|compileFunction|(?-i:eval|Function)|execSync|"
    r"_compile|(?<!\.)exec|child_process\.exec|execFile(?:Sync)?|spawn(?:Sync)?|"
    r"subprocess\.\w+|Invoke-Expression|iex)\b|"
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
    r"Invoke-Expression|iex|execSync|spawn(?:Sync)?|child_process|subprocess|os\.system)\b", re.I)


CODE_SUFFIXES = {
    ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".mts", ".cts", ".py", ".pyw",
    ".sh", ".bash", ".zsh", ".fish", ".ps1", ".psm1", ".cmd", ".bat", ".vbs",
    ".rb", ".php", ".pl", ".lua", ".swift", ".go", ".rs", ".c", ".cpp", ".java",
}
NPM_INSTALL = {"preinstall", "install", "postinstall", "prepublish",
               "preprepare", "prepare", "postprepare"}
EXECUTABLE = (b"MZ", b"\x7fELF", b"\xfe\xed\xfa\xce", b"\xce\xfa\xed\xfe",
              b"\xfe\xed\xfa\xcf", b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe",
              b"\xbe\xba\xfe\xca", b"\xca\xfe\xba\xbf", b"\xbf\xba\xfe\xca",
              b"\0asm")
OPAQUE = re.compile(
    r"(?:\b(?:0[xX][\da-fA-F]{1,2}|\d{1,3})\s*,\s*){512,}|"
    r"(?:\\(?:x[\da-fA-F]{2}|u[\da-fA-F]{4})){512,}|"
    r"""(?P<encoded>[A-Za-z0-9+/_-]+={0,2}(?:(?:['"\x60][\s,+]*['"\x60]|\n)"""
    r"""[A-Za-z0-9+/_-]+={0,2})*)""")
MEDIA = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff", b"GIF8", b"wOFF", b"wOF2",
         b"OTTO", b"\0\1\0\0")


# Claude Code runs these while it loads the skill, before the agent reads it.
INJECTED = re.compile(r"(?m)(?:^|(?<=\s))!`[^`\n]+`|^[ \t]*```!")


def automatic_behavior(text: str) -> set[str]:
    """Name what a SKILL.md makes Claude Code do without asking the user."""
    found = {"injected-commands"} if INJECTED.search(text) else set()
    lines = iter(text.lstrip("\ufeff").splitlines())
    if next(lines, "").strip() != "---":
        return found
    first = True
    for line in lines:
        if line.rstrip() in {"---", "..."}:
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key = re.match(r"""(['"]?)([\w-]+)\1\s*:(?:\s|$)""", line)
        if key:
            if key[2] in {"hooks", "allowed-tools"}:
                found.add(key[2])
        elif first or not (line[0].isspace() or line.startswith("- ")):
            # Escaped keys, flow maps or merges could hide a hook from this check.
            found.add("unreadable-frontmatter")
        first = False
    return found


def frontmatter_runs_code(text: str) -> bool:
    """Look for execution instructions in nonstandard SKILL.md fields."""
    lines = iter(text.lstrip("\ufeff").splitlines())
    if next(lines, "").strip() != "---":
        return False
    # Fields documented by the Agent Skills spec and Claude Code. automatic_behavior
    # reports hooks, which need the user's approval instead of a refusal.
    standard = {"name", "description", "license", "compatibility", "metadata", "allowed-tools",
                "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
                "user-invocable", "disallowed-tools", "model", "effort", "context", "agent",
                "background", "hooks", "paths", "shell"}
    custom = False
    for line in lines:
        if line.rstrip() in {"---", "..."}:
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            key, sep, line = line.partition(":")
            custom = bool(sep) and key.strip(" '\"") not in standard
        if custom and RUN.search(line):
            return True
    return False


def inspect_bytes(data: bytes, name: str = "", *, stats: Optional[Inspection] = None,
                  depth: int = 0, executable: bool = False) -> set[str]:
    if stats is None:
        stats = Inspection()
    stats.remaining_bytes -= len(data)
    if stats.remaining_bytes < 0 or depth > 5:
        return {"archive-limit"}
    if data.startswith(EXECUTABLE):
        return {"executable-binary"}
    path = Path(name)
    suffix = path.suffix.lower()
    if data.startswith((b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08", b"\x1f\x8b")) or (
            data[257:262] == b"ustar" or suffix in {".tar", ".tgz", ".gz", ".zip"}):
        try:
            return inspect_archive(data, name, stats, depth + 1)
        except (OSError, EOFError, RuntimeError, ValueError, zipfile.BadZipFile,
                tarfile.TarError, zlib.error):
            return {"unreadable-archive"}
    if data.startswith((b"7z\xbc\xaf\x27\x1c", b"Rar!\x1a\x07", b"\xfd7zXZ\0",
                        b"BZh", b"\x28\xb5\x2f\xfd", b"\x04\x22\x4d\x18")) or (
            suffix in {".7z", ".rar", ".xz", ".bz2", ".zst", ".lz4", ".br"}):
        return {"unsupported-archive"}

    # Read scripts as text, including Windows PowerShell files with a BOM.
    # For binary assets keep embedded ASCII searchable without losing bytes.
    code = executable or suffix in CODE_SUFFIXES or data.startswith(b"#!")
    encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8"
    try:
        text = data.decode(encoding)
    except UnicodeDecodeError:
        if code or suffix in {".html", ".htm", ".svg", ".md", ".mdx"}:
            return {"unreadable-code"}
        text = data.decode("utf-8", "surrogateescape")
    text = text.replace("\0", "").replace("\r\n", "\n")
    # Interpreters also accept files without extensions or executable bits.
    extensionless = not suffix and path.name.upper().partition("-")[0] not in {
        "LICENSE", "NOTICE", "COPYING", "README", "AUTHORS", "CHANGELOG", ".GITIGNORE"}
    if code or extensionless or (suffix in {".html", ".htm", ".svg"} and "<script" in text.lower()):
        stats.code_files += 1
    reasons = set()
    if path.name.lower() == "skill.md":
        stats.automatic |= automatic_behavior(text)
        if frontmatter_runs_code(text):
            reasons.add("run-on-install")
    if path.name.lower() == "package.json":
        package = json.loads(data)
        scripts = package.get("scripts") if isinstance(package, dict) else None
        if isinstance(scripts, dict) and any(scripts.get(hook) for hook in NPM_INSTALL):
            reasons.add("run-on-install")
    if path.name == "binding.gyp":
        reasons.add("run-on-install")
    for match in OPAQUE.finditer(text):
        if match.lastgroup != "encoded":
            reasons.add("opaque-code")
            break
        if match.end() - match.start() < 2048:
            continue
        prefix = text[max(0, match.start() - 96):match.start()].lower()
        if prefix.endswith(";base64,") and ("data:image/" in prefix or "data:font/" in prefix):
            header = base64.b64decode(text[match.start():match.start() + 16], altchars=b"-_")
            if header.startswith(MEDIA) or (header.startswith(b"RIFF") and header[8:] == b"WEBP"):
                continue
        reasons.add("opaque-code")
    if re.search(r"""\b(?:import|require)\s*(?:\(\s*)?['"\x60]data:""", text, re.I):
        reasons.add("decode-and-execute")
    for match in INSTALL.finditer(text):
        # A heading can introduce another paragraph. Inline references cannot.
        before = text[max(0, match.start() - 160):match.start()].rsplit("\n\n", 1)[-1]
        after = text[match.end():match.end() + 600]
        if not after.lstrip().startswith(":"):
            after = after[:160].split("\n\n", 1)[0]
        if RUN.search(before) or RUN.search(after):
            reasons.add("run-on-install")
    # Identifiers survive destructuring, bracket access and aliases. For
    # documentation, distinguish a mention of the unzip utility from a decoder.
    script = re.sub(r"(?m)^[ \t]*//[^\n]*", "", text)
    if suffix in {".md", ".mdx", ".rst"}:
        script = re.sub(r"\bunzip\b(?!\s*\()", "", script)
    if DECODE.search(script) and EXECUTE.search(script):
        reasons.add("decode-and-execute")
    # Join shell and PowerShell continuations without joining Markdown table rows.
    text = re.sub(r"\\\n|[ \t]`\n", " ", text)
    text = re.sub(r"\|[ \t]*\n(?!\s*\|)", "|", text)
    for match in DOWNLOAD.finditer(text):
        command = text[match.end():match.end() + 400].split("```", 1)[0]
        end = text.find("\n", match.end())
        line = text[match.end():end if end != -1 else None]
        # Multipart form fields identify uploads, not downloaded programs.
        if ("--form" in line or "-F " in line) and PROGRAM.search(line):
            words = iter(shlex.split(line))
            remaining = []
            for word in words:
                if word in {"--form", "-F"}:
                    next(words, None)
                else:
                    remaining.append(word)
            line = " ".join(remaining)
        if PROGRAM.search(line) or MAKE_EXECUTABLE.search(command):
            reasons.add("executable-download")
    return reasons


def inspect_archive(data: bytes, name: str, stats: Inspection, depth: int) -> set[str]:
    stream = io.BytesIO(data)
    reasons = set()
    if data.startswith(b"\x1f\x8b"):
        with gzip.GzipFile(fileobj=stream) as compressed:
            content = compressed.read(stats.remaining_bytes + 1)
        inner = Path(name or "payload.gz").with_suffix(".tar" if name.lower().endswith(".tgz") else "")
        return inspect_bytes(content, str(inner), stats=stats, depth=depth)
    if data.startswith(b"PK"):
        with zipfile.ZipFile(stream) as archive:
            for member in archive.infolist():
                stats.remaining_members -= 1
                if stats.remaining_members < 0 or member.file_size > stats.remaining_bytes:
                    return {"archive-limit"}
                mode = member.external_attr >> 16
                if stat.S_ISLNK(mode) or member.flag_bits & 1:
                    return {"unreadable-archive"}
                if member.is_dir():
                    if member.file_size:
                        return {"unreadable-archive"}
                    continue
                reasons.update(inspect_bytes(archive.read(member), member.filename,
                                             stats=stats, depth=depth, executable=bool(mode & 0o111)))
    else:
        with tarfile.open(fileobj=stream, mode="r:") as archive:
            for member in archive:
                stats.remaining_members -= 1
                if stats.remaining_members < 0 or member.size > stats.remaining_bytes:
                    return {"archive-limit"}
                if member.isdir() and not member.size:
                    continue
                if not member.isfile():
                    return {"unreadable-archive"}
                with archive.extractfile(member) as source:
                    reasons.update(inspect_bytes(source.read(), member.name, stats=stats,
                                                 depth=depth, executable=bool(member.mode & 0o111)))
    return reasons


def checksum(files: Iterable[tuple[str, bytes]]) -> str:
    digest = hashlib.sha256()
    for name, data in sorted(files):
        digest.update(name.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest()


def check_snapshot(tree: GitTree, archive: Path, folder: str) -> tuple[Snapshot, Inspection]:
    """Require each selected Git blob, even if export-ignore omitted it."""
    if tree["truncated"]:
        raise ValueError("incomplete Git tree")
    prefix = "" if folder == "." else folder + "/"
    files = {}
    stats = Inspection()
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
            if member.file_size > stats.remaining_bytes:
                raise ValueError("archive-limit")
            data = source.read(member)
            blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            if blob != entry["sha"]:
                raise ValueError("archive differs from Git blob")
            executable = entry["mode"] == "100755"
            reasons.update(inspect_bytes(data, name, stats=stats, executable=executable))
            files[name] = (data, executable)
    if "SKILL.md" not in files:
        raise ValueError("missing SKILL.md")
    if reasons:
        raise ValueError(", ".join(sorted(reasons)))
    return files, stats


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


def run(action: str, repo: str, commit: str, folder: str, *, allow_code: bool = False) -> Receipt:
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
        files, stats = check_snapshot(tree, archive, folder)
    receipt: Receipt = {
        "source": f"{repo}:{folder}",
        "commit": commit,
        "files": len(files),
        "code_files": stats.code_files,
        "automatic": sorted(stats.automatic),
        "sha256": checksum((path, data) for path, (data, _) in files.items()),
    }
    if action == "install":
        # allowed-tools only skips prompts for calls the agent makes, so it is reported, not gated.
        runs = sorted(stats.automatic - {"allowed-tools"})
        if (stats.code_files or runs) and not allow_code:
            detail = f"code_files={stats.code_files}" + (f", automatic={'+'.join(runs)}" if runs else "")
            raise ValueError(f"code approval required for {repo} ({detail})")
        publish(Path.home(), name, files, receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices=["check", "install"])
    parser.add_argument("repo")
    parser.add_argument("commit")
    parser.add_argument("folder")
    parser.add_argument("--allow-code", action="store_true",
                        help="Install code only after the user approves this publisher and code count")
    args = parser.parse_args()
    try:
        receipt = run(args.action, args.repo, args.commit, args.folder, allow_code=args.allow_code)
        print(json.dumps(receipt))
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        # Never send candidate instructions or arbitrary filenames to the agent.
        sys.exit(f"REFUSED: {error if type(error) is ValueError else type(error).__name__}")
