# Week 2 · Testing a DSA tutor

Disha Agarwal · 25B2486 · [dishaiit09-beep](https://github.com/dishaiit09-beep/WiDS-DAV-DSA-Tutor)

## Setup

The test run used Linux, Python 3.12 and g++ with address and undefined-behaviour sanitizers. The tutor ran in **tools-only mode**, without Ollama. This made it possible to check each diagnosis against an actual program run. The Windows setup had previously blocked a PyTorch DLL.

## 1. Running code safely

The first three examples looked like the same complaint from a student. Their code did not work. Running them gave three different places to start.

| Example | Observation | What to check |
|---|---|---|
| Next greater element | Runtime error on line 8 | The loop reads the top of an empty stack. |
| Climbing 45 stairs | The C++ process hit the two-second limit | The recursive calls repeat the same work. |
| Fixed-length window | Missing colon on line 7 | Check the syntax before discussing the output. |

The window problem was the useful surprise. Repair A added the colon and printed 0, even though the best valid window summed to −3. Repair B changed the initial value on line 5 as well. The checker rejected B because the compiler had only flagged line 7. Otherwise the tutor would have silently fixed the very bug it needed to explain.

These limits are for classroom programs. The runner does not provide full isolation from hostile code.

## 2. Building the bug set

[Four entries](../benchmark/bug_set/dishaiit09-beep.jsonl) cover three different mistakes and one correct solution. All four passed the validator and its mix checks.

| Problem | What made the samples insufficient | Check |
|---|---|---|
| First occurrence | The last position was excluded by the final bounds check. | Searching for 8 in [2, 5, 8] gives −1 instead of 2. |
| Closed intervals | Extending an interval works, but nesting can shrink it. | [1, 9], [2, 3], [6, 7] should stay merged as [1, 9]. |
| Range sums in C++ | The single-element branch hid the boundary mistake. | In [7, 4, 6], the sum from 2 through 3 is 10. The code includes 7 and prints 17. |
| Pair sum | Four identical values can make the answer look double-counted. | With four ones and a target of 2, earlier complements contribute 0 + 1 + 2 + 3 = 6 pairs. |

The last entry checks whether the tutor can leave correct code alone. Each pair is counted once, when the later index is visited.

## 3. Stress testing

The random test for mentors-01 found a mismatch after 42 cases. Four shrink steps reduced it to two numbers, [1, 1]. The reference printed 2 and the student printed 1. The loop starts at the second number with a running sum of zero, so the first 1 never contributes to a longer subarray.

Removing either number loses the failure. The shrinker checks both input validity and the mismatch again after each proposed change. This gives a small reproducible example, without claiming it is the only possible minimum.

## 4. Measuring speed

The running times for mentors-11 were noisy at small sizes. For example, n = 16 took less time than n = 8. Each size used the fastest of three runs on the same generated input.

| n | Seconds |
|---:|---:|
| 1,024 | 0.192 |
| 2,048 | 0.595 |
| 4,096 | 1.797 |
| 8,192 | Timed out at 4 seconds |

The fitted slope was 1.36. The checker returned “not sure” for the growth class and “too slow” for the verdict. Those answers fit together. The exact growth class was unclear, but the program was already timing out far below the limit of 200,000 elements.

## 5. How the agent chose tools

On the first-occurrence problem the tutor ran both samples successfully. It then ran a stress test. The fifth generated case was a one-element array containing the target. The answer should have been index 0, yet the program returned −1. The agent stopped there. Timing a program that already gives a wrong answer would not help with this doubt.

A reported bug needs a failed tool check. The agent asks for a retry on malformed JSON and can fall back to the same tool sequence without a model. The example also exposed a separate issue. The suggested reading was about string search, even though the code was searching a sorted array.

## 6. Measuring the tutor

The [tools-only run](tables/bug_eval_tools.md) covered all 19 available entries, including 15 from the mentors. It detected 14 of the 16 faulty submissions and left all three correct programs alone. The evaluator recorded no unsupported bug claims and flagged no code leaks in 19 replies. Average time per doubt was 11 seconds on this machine.

The two misses were mentors-09 and mentors-10. The tutor found the missing colon and missing semicolon. It had no repaired version to run, so it could not test the interval comparison or the distance overflow. This explains why the syntax score was 2 of 2 while the overall bug count was 14 of 16.

A useful contrast was mentors-02. Small inputs missed the overflow. On a large-value case, the expected range sum was 2,249,999,973, beyond the maximum signed 32-bit integer. The sanitizer caught it on line 11. Changing the values matters even when the array is short.

## Reproducing the run

From the repository root with the Week 1 corpus built and g++ available, run the following commands.

```bash
python -m pytest tests/week1 tests/week2 tests/midterm
python benchmark/validate_code_sets.py benchmark/bug_set/dishaiit09-beep.jsonl
python scripts/agent.py --bug dishaiit09-beep-01 --no-model --show-steps
python scripts/eval_bugs.py --mode tools
```

All 165 tests passed, including the optional checks and the eight midterm routing tests. The [midterm report](midterm.md) covers the hint filter experiment. The 19-entry benchmark and the separate hidden-doubts evaluation use different inputs.
