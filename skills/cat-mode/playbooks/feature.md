# New feature

1. **Trace the path it joins.** Follow the closest existing feature from entry
   point to stored or displayed result. Note where the new behavior attaches
   and what it can reuse before naming any new file.
2. **Settle the data before the logic.** Write down the states and fields it
   needs and the combinations that must not exist, then each signature that
   crosses a module with one real call. Prefer one state value or table to
   several flags. Logic written first locks in whatever shape it happened to
   use.
3. **Settle an open design by running it.** When two shapes are both plausible
   and cheap, build the smallest version of each in a scratch copy and compare
   them on the case most likely to break. Ask the user only when the choice
   changes what they get.
4. **Build blockers, then one thin slice.** Finish the migration, contract or
   shared helper that other parts wait on. Then carry one real case from input
   to visible result on the surface the user will use, before adding other
   cases, error states or options. A wrong attachment point is cheap to move
   only now.
5. **Widen one case at a time**, running the slice again after each. Stop at
   what the request named and put further ideas in the report.
