# New feature

1. **Open the closest existing feature** and follow it from entry point to
   stored or displayed result. Build on the pieces it already uses.
2. **Add the data before the logic**: the type, table or state first, then the
   code that uses it. Prefer one state value to several flags.
3. **Run one real case end to end** on the surface the user will use, before
   adding other cases, error states or options. A wrong connection is cheap to
   move only now. If the case needs a screen, open
   [cat-design](../../cat-design/SKILL.md) first when it is installed.
4. **Add the rest, up to what was asked.** Put further ideas in the report.
5. **Try to break it before reporting.** Put the new thing into the test inputs
   the project keeps for its other features, with their options on. Check each
   output for what you promised, not only that it matches the old code. If a
   promise fails there, fix it, even if the old code fails the same way.
