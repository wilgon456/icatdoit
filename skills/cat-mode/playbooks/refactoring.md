# Refactoring

1. **Run a behavior check before the first edit.** It covers the outputs, errors
   and side effects callers rely on; write one if none exists. Types and lint
   do not count. Once the code moves, the old behavior can no longer be
   recorded.
2. **Move in small steps, deletions first**, and run that check after each.
   Switch every caller and remove the old version in the same change.
3. **After a rename, search for the old name** in strings, config and docs. The
   compiler does not see those.
4. **Keep behavior as it is.** Fix a bug you find in a separate change if the
   request covers it; otherwise report it.
5. **Revert any part that removed nothing**: no branch, layer, duplicate or
   state fewer than before.
