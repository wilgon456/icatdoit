# Refactoring

1. **Pin current behavior on the untouched code.** List what callers rely on:
   outputs, errors, ordering, side effects. Run a check that captures them,
   and write it first where none exists. Types and lint do not pin behavior.
   After the first move, the old behavior is no longer there to record.
2. **Name what the new shape removes.** Describe the modules, types and calls
   you would choose if building this today, and which branches, layers or
   invalid states disappear. If nothing does, leave the code as it is.
3. **Delete before you move.** Take out dead code, wrappers with one caller and
   repeated checks as their own step, and run the pin. What is gone need not
   be migrated.
4. **Move in steps that each keep the pin green.** When an interface changes,
   switch all its callers and remove the old version in the same change, with
   no shim left between them. After a rename, search strings, config and docs
   for the old name; the compiler does not see those.
5. **Keep behavior changes out.** If a bug or missing feature turns up, finish
   the structural change against the pin first. Then fix it separately if the
   request covers it, or report it.
6. **For a larger reshape, compare old and new directly.** Run the starting
   version from a separate worktree or copy on the same inputs and diff the
   outputs. Revert any part that leaves as much to follow as before.
