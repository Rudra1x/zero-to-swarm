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
