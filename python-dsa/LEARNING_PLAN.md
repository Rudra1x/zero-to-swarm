# 🧊 Python DSA → Big Tech: Learning Plan

> From "I know lists and dicts" to **big-tech coding interviews** for Data Scientist / AI Engineer / ML Engineer roles.
> Learn modular Python + data structures & algorithms by writing the code yourself (no AI autocomplete),
> then prove it by building **CalibCache** as the capstone.

---

## 🎯 Goal

Pass big-tech coding rounds (LeetCode medium/hard level) and ML-coding rounds, and write clean, modular, tested Python without an AI assistant.

**Already known (prerequisites ✅):** Python basics (lists, dicts, loops, functions) · data science work (pandas/NumPy level) · LLM / prompt basics.
**Gap:** writing modular code alone · data structures & algorithms · interview problem solving under time.

**Schedule:** 6 days/week · 1 topic per day if it's medium/long, 2 if short · target **~18.5 weeks: course content done by 30 Apr 2027, mock interviews 1–7 May 2027** (see 📅 Schedule) · runs in parallel with *Zero to Swarm*.

---

## 🔁 How each module works

```
 ┌──────────┐   ┌───────────┐   ┌───────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
 │ 1. LEARN │──▶│ 2. CODE   │──▶│ 3. SOLVE  │──▶│ 4. BRICK │──▶│ 5. TEST  │──▶│ 6. NOTES │──▶│ 7. NEXT  │
 │ in chat  │   │ build the │   │ LeetCode  │   │ capstone │   │ interview│   │ revision │   │  MODULE  │
 │why→what  │   │ structure │   │ patterns  │   │ piece for│   │+practical│   │+flashcard│   │          │
 │→how      │   │ by hand   │   │ (timed)   │   │CalibCache│   │          │   │          │   │          │
 └──────────┘   └───────────┘   └───────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘
```

**Lesson loop (every concept):** Why → What → How → Predict → Do → Break → Explain back

**🤝 Learning contract:** one idea per message · 2 gate questions after each idea (no answer → no next) · contrast pairs · interview template *What → Why → How → When not / trade-off* · learner guesses first, runs every file + 1 break, tries before asking for solutions, types all code (no AI autocomplete).

**Code method:** 🦴 skeleton comments first → 🧰 2-min Python toolkit drill → 🪜 4–6 small versions, one idea each → 🔍 predict + trace tables → 📄 blank-page challenge per phase.

**Visuals:** ASCII diagrams in chat · [VisuAlgo](https://visualgo.net/en) and [Python Tutor](https://pythontutor.com/) for animations and step-by-step tracing.

---

## ⚔️ Warrior training: solving problems you've never seen

> Memorizing 500 solutions loses to one unseen question. The real skill is **taking an unknown problem apart and solving it from start to end**, out loud, under time pressure. Every module trains this, not only the topic.

### The 7-step battle drill (every problem, every time)
```
 1. RESTATE      say it in your own words: input? output? what counts as "valid"?
 2. EXAMPLES     make 2 small examples + edge cases; solve them BY HAND
 3. CONSTRAINTS  read n → target Big-O   (n ≤ 20 → 2ⁿ · n ≤ 500 → n³ · n ≤ 10⁴ → n² · n ≤ 10⁶ → n log n or n)
 4. BRUTE FORCE  the dumbest correct idea + its Big-O (say it, even if too slow)
 5. BOTTLENECK   what work is repeated or wasted? → which pattern removes it?
 6. PLAN → CODE  plan as comments (skeleton) → then code, one comment at a time
 7. VERIFY       dry-run an example line by line · edge cases · final time/space · follow-ups
```

### 🧭 When you're stuck (the stuck protocol)
| Try | Question to ask yourself |
|---|---|
| Shrink it | Can I solve it for n = 1, 2, 3? What changes when I add one more item? |
| Do it by hand | How would I do this on paper? Which steps am I repeating? |
| Simplify it | What if the input were sorted? Only positive? 1-D instead of 2-D? |
| Walk the toolbox | Would a hash map, two pointers, a stack, a heap, binary search, BFS/DFS, union-find or DP make it easier? Go through the list. |
| Flip it | Work backwards from the answer? Count the complement? Binary-search the answer? |
| Name the shape | Is it secretly a graph? An interval problem? A "choose or skip" (DP) problem? |
| Talk | Ask the interviewer a clarifying question; say your partial idea out loud |

### How the course trains it
- **Pattern signal sheet:** you build your own table of *clue in the problem → pattern* (e.g. "contiguous subarray" → sliding window/prefix sum; "top k" → heap; "all combinations" → backtracking; "min steps" → BFS; "count ways / best value with choices" → DP). Grows every phase.
- **🥶 Cold problem every phase:** one problem where the pattern is NOT told; you name it and justify it before coding.
- **🔀 Variation drills:** after solving a problem, change one thing (input sorted? data streaming? k answers instead of 1? memory limited? numbers negative?) and adapt your solution.
- **🔍 Post-mortem after every problem:** "What clue should have told me the pattern?" goes into the signal sheet.
- **Mixed sets (interleaving)** from Module 3 on: problems from old and new topics shuffled, so you practise *choosing* the pattern, not just applying the one the chapter is about.
- **⚔️ War games:** a weekly timed round of never-seen problems from all topics so far, out loud, scored on **process** (rubric below), not only the final answer.
- **Hint ladder:** when stuck, hints come in steps (stuck protocol question → pattern family → key insight → skeleton), never the full solution first.

### War-game rubric (/10 per problem, how real interviewers score)
Understanding & questions 2 · Approach + trade-offs (brute → better) 2 · Correct, clean code 3 · Testing & edge cases 1.5 · Big-O + communication 1.5

---

## 📅 Schedule (6 days/week, Sunday off, ~1.5–2 h/day; shift dates if a day is missed)

**Daily routine:** 10 min recall warm-up → 60–80 min lesson (ideas + gates) → 15–20 min problems / drill → notes + push (tutor).
**Stop rule:** a phase done = stop for the day (or do due re-solves). Past 2 h mid-phase = stop, continue tomorrow.
**Day budget:** 1 phase/day if medium/long, 2 if short. Each module ends with a **test day** (interview + timed round + brick).

| # | Module | Days | Dates |
|---|---|---|---|
| 0 | Orientation, setup & Big-O | 3 | Wed 30 Dec 2026 → Fri 1 Jan 2027 |
| 1 | Modular Python I | 6 | Sat 2 Jan → Fri 8 Jan |
| 2 | Modular Python II | 6 | Sat 9 Jan → Fri 15 Jan |
| 3 | Arrays, strings, hashing | 9 | Sat 16 Jan → Tue 26 Jan |
| 4 | Linked lists, stacks, queues | 6 | Wed 27 Jan → Tue 2 Feb |
| 5 | Recursion, sorting, binary search | 9 | Wed 3 Feb → Fri 12 Feb |
| 6 | Trees, BSTs, tries | 9 | Sat 13 Feb → Tue 23 Feb |
| 7 | Heaps | 6 | Wed 24 Feb → Tue 2 Mar |
| 8 | Graphs | 12 | Wed 3 Mar → Tue 16 Mar |
| 9 | Backtracking & greedy | 6 | Wed 17 Mar → Tue 23 Mar |
| 10 | Dynamic programming | 12 | Wed 24 Mar → Tue 6 Apr |
| 11 | Randomized & probabilistic | 6 | Wed 7 Apr → Tue 13 Apr |
| 12 | ML coding round | 6 | Wed 14 Apr → Tue 20 Apr |
| 13 | 🏆 Capstone: CalibCache | 9 | Wed 21 Apr → Fri 30 Apr |
| 14 | 🎤 Mock interviews | 6 | Sat 1 May → Fri 7 May |

A day-by-day plan for each module is given when the module starts.

---

## 🧪 How you're tested

| Test | When | Format |
|---|---|---|
| Recall warm-up | Start of each session | 3 Qs from older topics (spaced repetition) |
| Predict / trace | During lessons | "What does this print?" + trace tables |
| Build from scratch | Each phase | Write the data structure yourself, test against Python's built-in (the *oracle*) |
| Problem set | Each phase | 3–8 LeetCode problems by pattern (easy → medium → hard) |
| 🥶 Cold problem | Each phase | Pattern not told: name it, justify it, solve it |
| 🔀 Variation drill | Each phase | Change one constraint of a solved problem, adapt the solution |
| ⚔️ War game | Weekly (from Module 3) | Never-seen mixed problems, timed, out loud, process rubric |
| Timed round | End of each DSA module | 2 problems, 45 min, talk out loud (like a real interview) |
| Interview round | End of each module | Concept · trade-off · complexity · debug · design |
| Practical round | End of each module | The capstone brick, reviewed from disk |
| **Final exam** | Course end | **Capstone: CalibCache** + mock interview loop |

**Score per answer (/10):** correctness 4 · depth 2 · trade-offs 2 · clarity 2. **Ratings:** ✅ ≥ 7.5 · 🟡 5–7.4 · 🔴 < 5 · 📖 learned from solutions (not scored, re-test later).

---

## 🗺️ Course map

| # | Module | Weeks | 🧱 Capstone brick |
|---|---|---|---|
| 0 | Orientation, setup & Big-O | 1 | repo skeleton, uv, pytest runs |
| 1 | Modular Python I: functions, modules, packages, typing, pytest | 1 | `calibcache/` package + first tests |
| 2 | Modular Python II: classes, dataclasses, dunders, iterators, generators | 1 | `Cache` interface (abstract base class) |
| 3 | Arrays, strings, hashing, two pointers, sliding window | 1.5 | exact tier + sliding-window counters |
| 4 | Linked lists, stacks, queues, deque | 1 | hand-built **LRU** |
| 5 | Recursion, sorting, binary search | 1.5 | threshold **calibration** |
| 6 | Trees, BSTs, tries | 1.5 | **prefix trie** tier |
| 7 | Heaps & priority queues | 1 | **TTL min-heap** + top-k |
| 8 | Graphs: BFS/DFS, topo sort, union-find, shortest paths | 2 | **union-find** clustering |
| 9 | Backtracking & greedy | 1 | (interview focus) |
| 10 | Dynamic programming | 2 | (interview focus) |
| 11 | Randomized & probabilistic algorithms, bits, vectors | 1 | **LSH** semantic index |
| 12 | ML coding round (NumPy from scratch) | 1 | embeddings + eval metrics |
| 13 | 🏆 Capstone: CalibCache | 1.5 | full library + eval harness + README |
| 14 | 🎤 Mock interview loop | 1 | resume line + system-design talk |

Capstone spec and research: [CAPSTONE.md](CAPSTONE.md).

---

## Module 0 — Orientation, setup & Big-O

**🎯 Aim:** a working setup, the habit of coding without AI help, and the language of efficiency.

**Objectives** (by the end you can):
- Run Python files and tests with `uv run` from VS Code's terminal
- Explain Big-O (time and space) and rank O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ)
- Count the Big-O of a short function by reading it
- Use the problem-solving method on an easy LeetCode problem

**Phases:**
- 0.1 How big-tech coding interviews work (rounds, what's scored, what DS/AI/ML roles add)
- 0.2 Setup: uv, `python-dsa/` layout, running files and pytest, LeetCode account, debugger basics
- 0.3 Big-O: counting steps, best/worst/average, space, amortized (intro)
- 0.4 ⚔️ The 7-step battle drill + stuck protocol + first 2 easy problems + start your pattern signal sheet

**Resources:** [Tech Interview Handbook](https://www.techinterviewhandbook.org/) · [Big-O cheat sheet](https://www.bigocheatsheet.com/) · [uv docs](https://docs.astral.sh/uv/)
**Checkpoint:** solve 2 easy problems from scratch, say the Big-O of each out loud.

---

## Module 1 — Modular Python I

**🎯 Aim:** write code in small, reusable, tested pieces instead of one long script.

**Objectives:**
- Split code into functions with one job each; use parameters, return values, default and keyword args
- Organize code into modules and packages; understand `import`, `__init__.py`, `if __name__ == "__main__"`
- Add type hints and read them; use `mypy`-style thinking
- Write pytest tests (asserts, fixtures, parametrize) before or with the code

**Phases:** 1.1 Functions done right · 1.2 Modules, packages & imports · 1.3 Type hints · 1.4 Testing with pytest · 1.5 Errors & exceptions (raise, custom exceptions, when to catch)
**Resources:** [Python tutorial §4–6, 8](https://docs.python.org/3/tutorial/) · [pytest docs: get started](https://docs.pytest.org/) · [Packaging tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/) · [Google Python style guide](https://google.github.io/styleguide/pyguide.html)
**🧱 Brick:** `calibcache/` package skeleton with a tested `normalize_prompt()` function.

---

## Module 2 — Modular Python II

**🎯 Aim:** model things as objects, and understand the Python features DSA code relies on.

**Objectives:**
- Write classes with `__init__`, methods, properties; know when a class beats a function
- Use `@dataclass`, `__repr__`, `__eq__`, `__len__`, `__iter__`, `__contains__`, `__hash__`
- Use inheritance vs composition; abstract base classes as interfaces
- Write iterators and generators (`yield`) and know why they save memory

**Phases:** 2.1 Classes & objects · 2.2 Dataclasses & dunder methods · 2.3 Composition, inheritance, ABCs · 2.4 Iterators & generators · 2.5 Python's built-in structures under the hood (list = dynamic array, dict = hash table, cost of each operation)
**Resources:** [Real Python: OOP in Python](https://realpython.com/python3-object-oriented-programming/) · [dataclasses docs](https://docs.python.org/3/library/dataclasses.html) · [Python tutorial §9 Classes](https://docs.python.org/3/tutorial/classes.html)
**🧱 Brick:** `Cache` abstract base class (`get`, `put`, `__len__`, `__contains__`) + a dict-backed reference implementation.

---

## Module 3 — Arrays, strings, hashing, two pointers, sliding window

**🎯 Aim:** master the patterns behind most "easy/medium" interview questions.

**Objectives:**
- Use arrays and strings with correct Big-O (slicing costs, string building)
- Use hash maps/sets for counting, grouping, lookups; explain how hashing and collisions work
- Recognize and code the patterns: prefix sums, two pointers, sliding window (fixed + variable)

**Phases:** 3.1 Arrays & strings · 3.2 Hash maps & sets (build a tiny hash map yourself) · 3.3 Prefix sums · 3.4 Two pointers · 3.5 Sliding window
**Resources:** [NeetCode roadmap: Arrays & Hashing, Two Pointers, Sliding Window](https://neetcode.io/roadmap) · [Problem Solving with Algorithms and Data Structures (free book)](https://runestone.academy/ns/books/published/pythonds3/index.html)
**🧱 Brick:** exact-match tier (hash of normalized prompt + model + params) + sliding-window hit-rate counter.

---

## Module 4 — Linked lists, stacks, queues, deque

**🎯 Aim:** pointer-based structures and the two "order" structures (LIFO, FIFO).

**Objectives:** build singly and doubly linked lists; reverse, merge, detect cycles (fast/slow pointers); use stacks (valid parentheses, monotonic stack) and queues/deque; explain when a linked list beats an array.
**Phases:** 4.1 Linked lists · 4.2 Fast & slow pointers · 4.3 Stacks & monotonic stack · 4.4 Queues & deque · 4.5 Design: LRU cache (LeetCode 146)
**Resources:** [NeetCode roadmap: Linked List, Stack](https://neetcode.io/roadmap) · [VisuAlgo: linked list](https://visualgo.net/en/list)
**🧱 Brick:** hand-built **LRU** (doubly linked list + hash map), tested against `OrderedDict`.

---

## Module 5 — Recursion, sorting, binary search

**🎯 Aim:** think recursively, know how sorting works, and binary-search anything monotonic.

**Objectives:** write and trace recursion (base case, call stack); implement merge sort + quicksort and explain their Big-O; binary search on arrays and on the answer space; know Python's `sorted`/`bisect`.
**Phases:** 5.1 Recursion & the call stack · 5.2 Sorting algorithms · 5.3 Binary search (classic) · 5.4 Binary search on the answer
**Resources:** [MIT 6.006 Spring 2020 (lectures 1–5)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [NeetCode roadmap: Binary Search](https://neetcode.io/roadmap) · [VisuAlgo: sorting](https://visualgo.net/en/sorting)
**🧱 Brick:** threshold **calibration**: sort labelled similarity scores, binary-search the lowest threshold that meets a target precision.

---

## Module 6 — Trees, BSTs, tries

**🎯 Aim:** hierarchical data and the traversals that solve most tree problems.

**Objectives:** build a binary tree and BST; DFS (pre/in/post-order, recursive + iterative) and BFS level order; height, diameter, lowest common ancestor; build a trie for prefix search.
**Phases:** 6.1 Binary trees & traversals · 6.2 BFS / level order · 6.3 BSTs · 6.4 Tree problem patterns · 6.5 Tries
**Resources:** [NeetCode roadmap: Trees, Tries](https://neetcode.io/roadmap) · [VisuAlgo: BST](https://visualgo.net/en/bst)
**🧱 Brick:** token-level **prefix trie** tier (shared system prompts / templates).

---

## Module 7 — Heaps & priority queues

**🎯 Aim:** always get the smallest/largest item fast.

**Objectives:** build a binary min-heap (sift up/down) and use `heapq`; top-k, k-way merge, median of a stream (two heaps); scheduling problems.
**Phases:** 7.1 Heap from scratch · 7.2 `heapq` + top-k · 7.3 Two heaps & k-way merge · 7.4 Scheduling / interval problems
**Resources:** [heapq docs](https://docs.python.org/3/library/heapq.html) · [NeetCode roadmap: Heap / Priority Queue, Intervals](https://neetcode.io/roadmap)
**🧱 Brick:** lazy **TTL min-heap** (per-content-type expiry) + top-k candidate selection.

---

## Module 8 — Graphs

**🎯 Aim:** model relationships and search them; this is where big-tech hard problems live.

**Objectives:** represent graphs (adjacency list/matrix); BFS/DFS on grids and graphs; topological sort; union-find (path compression + union by rank); Dijkstra; know when to use which.
**Phases:** 8.1 Graph basics & representations · 8.2 BFS/DFS + grid problems · 8.3 Topological sort · 8.4 Union-find · 8.5 Shortest paths (Dijkstra, intro Bellman-Ford) · 8.6 Mixed hard problems
**Resources:** [William Fiset graph theory (YouTube)](https://www.youtube.com/@WilliamFiset-videos) · [NeetCode roadmap: Graphs, Advanced Graphs](https://neetcode.io/roadmap) · [cp-algorithms: graphs](https://cp-algorithms.com/)
**🧱 Brick:** **union-find** clustering of paraphrase families + cluster-based train/test split.

---

## Module 9 — Backtracking & greedy

**🎯 Aim:** search all options cleanly (backtracking), or prove one choice is always safe (greedy).

**Objectives:** subsets, permutations, combinations, N-Queens; prune the search; spot greedy problems and justify them; intervals.
**Phases:** 9.1 Backtracking template · 9.2 Classic backtracking problems · 9.3 Greedy · 9.4 Intervals
**Resources:** [NeetCode roadmap: Backtracking, Greedy](https://neetcode.io/roadmap) · [Abdul Bari: algorithms (YouTube)](https://www.youtube.com/@abdul_bari)

---

## Module 10 — Dynamic programming

**🎯 Aim:** turn "try everything" into "remember answers": the hardest and most-asked big-tech topic.

**Objectives:** go recursion → memoization → tabulation → space optimization; 1-D DP, 2-D/grid DP, knapsack, LIS, LCS/edit distance, interval DP, DP on trees (intro); explain state, transition, base case.
**Phases:** 10.1 From recursion to memo · 10.2 1-D DP · 10.3 2-D / grid DP · 10.4 Knapsack family · 10.5 String DP (LCS, edit distance) · 10.6 Hard mix + timed rounds
**Resources:** [NeetCode roadmap: 1-D & 2-D DP](https://neetcode.io/roadmap) · [MIT 6.006 DP lectures 15–18](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [cp-algorithms: DP](https://cp-algorithms.com/)

---

## Module 11 — Randomized & probabilistic algorithms, bits, vectors

**🎯 Aim:** the algorithms behind AI infrastructure: approximate answers, fast.

**Objectives:** bit manipulation basics; random sampling (reservoir sampling); hashing tricks (Bloom filter, MinHash idea); cosine similarity, random-hyperplane LSH; exact vs approximate nearest-neighbour; recall@k.
**Phases:** 11.1 Bit manipulation · 11.2 Randomized algorithms & sampling · 11.3 Probabilistic structures · 11.4 Vectors, similarity & LSH
**Resources:** [NeetCode roadmap: Bit Manipulation, Math](https://neetcode.io/roadmap) · [vCache paper (context for the capstone)](https://arxiv.org/abs/2502.03771)
**🧱 Brick:** from-scratch **LSH** semantic index with a NumPy brute-force oracle and recall@1.

---

## Module 12 — ML coding round

**🎯 Aim:** pass the "implement it in NumPy" round that DS/AI/ML interviews add.

**Objectives:** vectorize with NumPy; implement from scratch: k-means, logistic regression + gradient descent, softmax, attention, metrics (precision, recall, F1, AUC idea), train/test split; explain complexity.
**Phases:** 12.1 NumPy vectorization · 12.2 Classic ML from scratch · 12.3 Metrics from scratch · 12.4 Attention from scratch
**Resources:** [Deep-ML problems](https://www.deep-ml.com/) · NumPy docs
**🧱 Brick:** embedding wrapper + precision / false-hit-rate / latency metrics module.

---

## Module 13 — 🏆 Capstone: CalibCache

**🎯 Aim:** assemble the bricks into a library a company could use, and prove it with numbers.
See [CAPSTONE.md](CAPSTONE.md) for the full spec, must-haves and things to avoid.
**Phases:** 13.1 Assemble the tiers + OpenAI-compatible wrapper · 13.2 Eval harness (global 0.85 vs calibrated) · 13.3 Benchmarks (latency, recall, $ saved, simulated) · 13.4 README, charts, "when NOT to cache"
**Checkpoint:** a tagged release + one resume line backed by your own numbers.

---

## Module 14 — 🎤 Mock interview loop

**🎯 Aim:** perform under real interview conditions.
**Phases:** 14.1 Timed coding rounds on never-seen problems (mediums + hards, talking out loud, war-game rubric) · 14.2 ML coding round · 14.3 "Walk me through your project" (CalibCache deep-dive + system-design follow-ups) · 14.4 Behavioural basics (STAR)
**Resources:** [Grind 75](https://www.techinterviewhandbook.org/grind75) · [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/)

---

## 📝 Notes system

One file per module in [`notes/`](notes/), filled in **phase by phase** (see [notes/README.md](notes/README.md) for the template):
TL;DR · key concepts · ASCII diagrams · Big-O table · 🧊 In CalibCache · patterns + problems solved · industry practice · mistakes to avoid · resources · interview Q&A · 🃏 flashcards · ❓ questions I missed · weak spots (🔴/🟡 inline).

Practice code lives in [`practice/module-XX/`](practice/), typed by the learner.

---

## 📊 Progress tracker

| # | Module | Status | Rating | Notes |
|---|---|---|---|---|
| 0 | Orientation, setup & Big-O | 🟢 in progress (0.1, 0.2 done) | 🟡 | [notes](notes/module-00-setup-big-o.md) |
| 1 | Modular Python I | ⬜ | – | – |
| 2 | Modular Python II | ⬜ | – | – |
| 3 | Arrays, strings, hashing | ⬜ | – | – |
| 4 | Linked lists, stacks, queues | ⬜ | – | – |
| 5 | Recursion, sorting, binary search | ⬜ | – | – |
| 6 | Trees, BSTs, tries | ⬜ | – | – |
| 7 | Heaps | ⬜ | – | – |
| 8 | Graphs | ⬜ | – | – |
| 9 | Backtracking & greedy | ⬜ | – | – |
| 10 | Dynamic programming | ⬜ | – | – |
| 11 | Randomized & probabilistic | ⬜ | – | – |
| 12 | ML coding round | ⬜ | – | – |
| 13 | 🏆 Capstone: CalibCache | ⬜ | – | – |
| 14 | 🎤 Mock interviews | ⬜ | – | – |

**LeetCode counter:** 0 solved (easy 0 · medium 0 · hard 0)

### Log
- **2026-12-29:** course designed; capstone CalibCache chosen by a sandboxed 9-agent research + debate panel (3/3 votes); files created.
- **2026-12-30:** Module 0 started; Phase 0.1 done (🟡, drill 4.5/10).
- **2026-12-30:** Phase 0.2 done (✅, drill 7.5/10).
