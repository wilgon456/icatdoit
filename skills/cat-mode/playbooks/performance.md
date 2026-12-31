# Performance

1. **Time the slow case before the first edit.** Use realistic data and the
   build users run, repeat it to see the spread, and save its output. If the
   request names no target, aim for a gain clearly larger than the spread.
2. **Profile that same run** and work on what takes the most time, not on what
   looks slow in the source.
3. **Remove work before speeding it up.** Drop what nobody uses, keep results,
   run it less or later. Only then run parts in parallel or make them faster.
4. **Change one thing, then time it again** with the same command and data.
   Revert it unless the gain exceeds the spread and the output still matches.
5. **Report both times, the spread and any new cost**, such as memory, stale
   data or a slower next step.
