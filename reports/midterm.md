# Midterm · DSA Tutor
Disha Agarwal · 25B2486 · Option B, stronger hint checks

## 1. How the tutor handled a binary search doubt

“Why does my binary search sometimes say the number is absent even when it appears once?” This was the question in [entry 01](../benchmark/bug_set/dishaiit09-beep.jsonl). The program compiled and passed both samples. In tools-only mode, the tutor ran the samples first and then compared the program with a brute-force solution. The fifth test found a mismatch. Here is the actual reply.

```text
What I found:
On the input
1 3
3
the expected output is '0', but your code printed '-1'.

A question to think about:
Trace your code by hand on this input. At which step does it first differ from what you expected?

To read: Suffix Array > Applications > Finding a substring in a string; Suffix Automaton > Applications > First occurrence position
```

A single element is enough because the first index is also the last index. The final bounds check excludes it. The two reading suggestions missed the context. They discuss strings, while the input here is a sorted array.

## 2. How much of the answer does a hint give away?

The first filter blocked “What happens when k = 0?” because it treated the equals sign as code. It allowed “Would long long help here?” even though that gives away a possible fix for overflow.

The revised check allows a numerical condition after words like “when” and looks for concrete repair suggestions, named implementation choices and code fragments. Both runs used the same 30 labelled questions without a language model.

| Measure | Before | After |
|---|---:|---:|
| Hints giving away a solution that the filter caught | 10 of 15 | 15 of 15 |
| Safe questions wrongly blocked | 2 of 15 | 0 of 15 |

[Before](tables/midterm_leak_before.md) · [After](tables/midterm_leak_after.md) · [Comparison](tables/midterm_leak_compare.md)

The examples helped guide the rules. These numbers measure improvement on that set. New phrasings still need a separate check.

## 3. A missed bug

On mentors-09 the tutor correctly pointed out a missing colon on line 6. It stopped there because no repaired copy was available in tools-only mode. A second problem remained. The code treated [1, 2] and [2, 3] as separate even though both intervals contain 2. Catching the syntax error earned no credit for finding that logic bug.

## 4. Next experiment

For a missing colon, try adding just that token on the flagged line in a temporary copy. Reject any other edit, compile again and stress test only if the check passes. Compare the two versions on fresh examples with both syntax and logic errors, plus controls with syntax errors alone. Count verified bugs found, false alarms and any changes outside the flagged lines.
