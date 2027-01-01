# Bug fix

1. **Reproduce it before the first edit.** Run something that fails on the
   surface where the bug was reported. If it does not fail, use the reported
   input and conditions, or log the suspect path until it does.
2. **Show the cause in output before the first edit.** Print the state that
   makes it fail. If that does not explain the failure, print again halfway
   between the last good state and the first bad one.
3. **Write the regression test before the fix** where the project has a cheap
   place for one, and watch it fail for the reported reason. A test first run
   after the fix may pass without ever touching the bug.
4. **Fix where the state first goes wrong**, not where it surfaced. Remove your
   logging and failed attempts.
