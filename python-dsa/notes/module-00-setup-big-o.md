# Module 0: Orientation, setup & Big-O · Quick Notes

> Your thinking is the product; the code is the evidence.

**Running example:** `has_duplicate(nums)` → grows each phase (0.2 run + test · 0.3 slow vs fast + Big-O · 0.4 LeetCode 217 with the battle drill).

---

# Phase 0.1: How big-tech interviews work (2026-12-30) 🟡

## TL;DR
- Interviewers score **4 signals**: problem solving · coding · verification (testing) · communication. Correct code is only ~**1 of 4**.
- In a 45-min round, type the first line of code at about **minute 15**, after the approach is agreed.
- **Arrays/hashing** are asked most → foundation. **Graphs + DP** decide the hard big-tech rounds.

## The loop (DS / AI / ML)
```
 Recruiter ─► Online test ─► Phone screen ─► Onsite / virtual loop
 call         2–3 problems   1 coding        ├─ 2–3 coding rounds
              60–90 min      45 min          ├─ ML coding (NumPy)        (Module 12)
                                             ├─ ML / LLM system design   (CalibCache talk)
                                             └─ Behavioural
```

## The 4 signals
| Signal | Interviewer asks themselves | Drill step |
|---|---|---|
| 🧠 Problem solving | Did they clarify, brute-force, then improve? | 1–5 |
| ✍️ Coding | Clean, correct, readable? | 6 |
| 🧪 Verification | Did they test and find their own bugs? | 7 |
| 🗣️ Communication | Could I follow their thinking the whole time? | all |

## The 45-minute clock
```
  0– 5  intro + read      5–12  restate · examples · constraints     12–17  brute force → bottleneck → better idea
 17–35  plan as comments → code      35–42  verify (dry run, edge cases, Big-O)      42–45  your questions
```

## Contrast pairs
- **Narrating vs thinking out loud:** narrating says *what your hands do* ("now a for loop"). Thinking out loud says *why* ("a set, because lookup is O(1)"). Only the second one scores.
- **DS vs MLE interview:** DS = can you *analyse* data correctly (stats, A/B tests, metrics; coding often medium). MLE / AI engineer = can you *build* software (same coding bar as software engineers, medium–hard) + ML coding + system design.

## Topic frequency
```
 MOST  arrays · strings · hashing · two pointers · sliding window   (Mod 3)
       trees · graphs · BFS/DFS                                     (Mod 6, 8)
       heaps · binary search · linked lists · stacks                (Mod 4, 5, 7)
 HARD  dynamic programming · backtracking                           (Mod 9, 10)
```

## 🧊 In CalibCache
- CalibCache is your answer to the **system-design round**: you built and measured a real system, so you can discuss trade-offs from experience (cost vs wrong hits, LSH vs brute-force latency, how you proved it).
- Real life: companies running support bots pay for repeated questions; caching cuts the bill, wrong reuse hurts users.

## 🏭 Industry practice
- Big-tech coding rounds use a written rubric with these signals; interviewers write notes during the round. Silence = nothing to write.
- Many companies let you choose Python. It's short to write, which leaves more time to think.

## ⚠️ Mistakes I made
- Skipped the 🤔 guess 3 times in a row (fix: the guess is the first thing I write, every idea).
- Gave the **what** but not the **why** (CalibCache answer) → finish every answer with "because…".
- Left out the **trade-off** in the template drill (same gap as in Zero to Swarm).
- Postponed the "think out loud" rewrite → 📖 comes back in 0.4.

## 📚 Resources
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/): what rounds look like, how to prepare.
- [NeetCode roadmap](https://neetcode.io/roadmap): topic order used in this course.

## 🎤 Interview Q&A
- **Why explain a brute force before the optimal solution?** It proves you understand the problem, earns partial credit, and shows reasoning rather than memory. It also exposes the bottleneck (repeated work) that the better pattern removes, and it becomes your test oracle. *Trade-off:* if it's obvious, state it + its Big-O in one sentence and move on.
- **What does an interviewer score besides correct code?** How you understand the problem, how you reach the approach, whether you test your own code, and whether they can follow your thinking.

## 🃏 Flashcards
- **What four things does a coding interviewer score?** → How you solve the problem, how well you write the code, whether you test it yourself, and how clearly you explain your thinking.
- **When should you start typing code in a 45-minute interview?** → After about 15 minutes, once you have explained your plan and the interviewer agrees with it.
- **Why is starting to code at minute 2 a mistake?** → You may build the wrong thing, and the interviewer never sees you understand and plan, which is a big part of the score.
- **What is a brute force?** → The simplest solution that gives the right answer, even if it is slow.
- **Why say the brute force first?** → It shows you understand the problem, gives you a fallback, and points to the slow part you need to remove.
- **What is the difference between narrating and thinking out loud?** → Narrating says what you are typing; thinking out loud says why you chose it and what it costs, which is what gets scored.
- **Why does an ML engineer face harder coding rounds than a data scientist?** → Big tech treats ML engineers as software engineers, so they get the same medium-to-hard coding bar.

## ❓ Questions I missed
- *Correct code but "no hire": why?* → No explanation, no self-testing, jumped straight to the answer (looks memorized), or needed many hints.
- *Why could CalibCache help in system design?* → Because you built and measured it, so you can discuss real trade-offs and how you proved them.
- *Template drill: trade-off of brute force?* → If it's obvious, mention it and its Big-O in one sentence; don't spend 10 minutes coding it unless asked.

## Weak spots
- 🟡 Giving the **why** and the **trade-off**, not just the what.
- 📖 Thinking out loud ("I'll use a ___ so that ___, which costs ___"): re-test in 0.4.

---

# Phase 0.2: Setup: run, assert, pytest, tracebacks (2026-12-30) ✅

## TL;DR
- Run project code with **`uv run`**: always this project's Python 3.12 + its packages.
- A **test** = expected answer (worked out by hand) vs actual answer (from the code). `assert` checks one; **pytest** runs many, independently, and reports every failure.
- Read a **traceback bottom-up**: last line = *what* broke, the `File … line` above it = *where*.

## Picture
```
 has_duplicate.py                         test_has_duplicate.py
 ┌──────────────────────────────┐         ┌──────────────────────────────────────────┐
 │ def has_duplicate(nums): ... │◄─import─│ from has_duplicate import has_duplicate  │
 │                              │         │ def test_empty_list():                   │
 │ if __name__ == "__main__":   │         │     assert has_duplicate([]) == False    │
 │     (runs only when run      │         │       actual (code) ──┘        └ expected │
 │      directly, not imported) │         └──────────────────────────────────────────┘
 └──────────────────────────────┘          uv run pytest <folder> -v → "5 passed"
```

## Key concepts
- **`uv run python file.py`** uses `.venv` (Python from `.python-version`, packages from `uv.lock`). A plain `python` may be another Python → `ModuleNotFoundError`. An activated venv also works, but `uv run` needs no activation and syncs packages.
- **`range(start, stop)`**: stop is NOT included. `range(i + 1, n)` = only items *after* i (skips comparing an item with itself and repeated pairs).
- **`if __name__ == "__main__":`** code under it runs only when the file is run directly, not when imported (so tests can import the function without running your checks).
- **`assert <condition>, "message"`**: silent if the condition is True; otherwise `AssertionError` + message, and the program **stops**. Any condition works (`2 > 1`, a non-empty list), not only `==`.
- **pytest finds tests by name:** file `test_*.py`, functions `test_*`. Wrong name = silently skipped.

## Contrast pairs
- **`assert` in a file vs pytest:** assert stops at the **first** failure; pytest runs **every** test and lists **all** failures.
- **Code wrong vs test wrong:** a failing test means the code *or* your expected answer is wrong. Check which before "fixing" code.
- **"Is the list OK?" vs "does it have a duplicate?":** `has_duplicate([1, 2, 3])` answers the second question → `False`.

## Traceback, bottom-up
```
Traceback (most recent call last):        ← most recent call LAST → read from the bottom
  File "...", line 13, in <module>        ← 3. where it started
  File "...", line 6, in has_duplicate    ← 1. WHERE it broke
    if nums[i] == nums[j]:
IndexError: list index out of range       ← 0. WHAT broke
```

## 🧊 In CalibCache
- Every brick is tested with pytest against an **oracle** (a trusted reference): your LRU vs `OrderedDict`, your LSH vs NumPy brute force. Same idea as today: expected vs actual.
- Real life: every company runs the full test suite automatically on each code change (CI) and blocks the change if a test fails.

## 🏭 Industry practice
- Tests live in separate `test_*.py` files; CI (e.g. GitHub Actions) runs `pytest` on every push.
- One test per behaviour, named after the behaviour (`test_empty_list`), so a failure explains itself.

## ⚠️ Mistakes I made
- Predicted only "all pass" without the reason (fine). Reasoning for assert mixed "the list has no duplicates" with "the answer is True" → fixed with the contrast pair above.
- Left the break in the file (`len(nums) + 1`) until reminded → always undo a break and rerun.
- Style: 1 blank line between functions (PEP 8 wants 2).

## 🧪 What the real runs taught
- `[1, 2, 3, 1]` did NOT crash with the off-by-one bug: `return True` exited before `j` hit the bad index. **A test can pass by luck** → always include a case where the loop runs to the end (no duplicates).

## 📚 Resources
- [pytest: get started](https://docs.pytest.org/) · [uv docs](https://docs.astral.sh/uv/) · [Python Tutor](https://pythontutor.com/) (watch `i` and `j` move step by step)

## 🎤 Interview Q&A
- **Why automated tests instead of prints?** Prints need a person to read and remember the right answer; tests check themselves, run with one command after every change, and report every failure. *Trade-off:* a print is quicker for exploring; tests cost time and are only as good as their expected answers.
- **How do you read a traceback?** Bottom-up: the last line is the error type and message, the line above is where it happened, the lines above that show the chain of calls.

## 🃏 Flashcards
- **Why use `uv run` instead of plain `python`?** → It always uses this project's own Python and packages, so you don't get "module not found" from running the wrong Python.
- **What does `range(1, 3)` give?** → The numbers 1 and 2; the stop number is never included.
- **What does `if __name__ == "__main__":` do?** → It runs the code under it only when you run that file directly, not when another file imports it.
- **What does `assert` do when the condition is false?** → It stops the program with an AssertionError and shows your message, if you wrote one.
- **How does pytest know which functions are tests?** → It runs files whose names start with `test_` and functions inside them that start with `test_`.
- **Why is pytest better than many asserts in one file?** → It runs every test even after one fails, and shows you all the failures at once.
- **Where do you start reading an error traceback?** → At the bottom: the last line says what went wrong, and the line just above says where.
- **A test fails. Is the code wrong?** → Not always; your expected answer in the test could be wrong, so check both.
- **How can a buggy function still pass a test?** → It can return early before reaching the bug, so you need tests that make the code run all the way through.

## ❓ Questions I missed
- *Why `== False` for `[1, 2, 3]`?* → The function answers "is there a duplicate?"; for `[1, 2, 3]` the right answer is no → `False`. Expected answers come from you, by hand.

## Weak spots
- 🟡 The sharp **why** for tests: prints need a human to read and remember the right answer.
