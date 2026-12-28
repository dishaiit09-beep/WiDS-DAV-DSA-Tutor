# Week 1 · DSA Tutor
Disha Agarwal · dishaiit09-beep

**Which search method should the tutor use?** With five chunks available, MiniLM recovered the largest fraction of the labelled articles among the default settings (80.8%). With ten slots, hybrid search reached 92.5%. These are retrieval scores. They do not measure how often the final explanation is correct.

[Read the ten answer comparisons](../outputs/baseline_vs_rag.md) · [Benchmark questions](../benchmark/concept_set/dishaiit09-beep.jsonl) · [Reproduction instructions](week1-run.md)

## Setup and scope

The experiment uses the pinned CP-Algorithms snapshot, the ten mentor questions and ten new questions across four topics (3 easy, 4 medium, 3 hard). No additional student sets were present in this fork. The Python implementation covers Tasks 0–5, including the optional chunk sizing, sparse BM25 index, cached embeddings, rank fusion, MRR, call logging and retries. The Week 1 suite passed all 40 tests. The benchmark validator returned zero errors and zero warnings.

Local inference uses Qwen2.5-0.5B-Instruct Q4_K_M with llama.cpp. MiniLM-L6-v2 ran as an ONNX export with mean pooling over non-padding tokens and row normalization. These runs used Linux and Python 3.12. The Windows machine blocked a PyTorch DLL. No Groq credentials were used.

## Task 0 · What did the model get wrong?

On the linked list question the plain model suggested starting at the tail, then said to put both pointers at the head. In a cyclic list there may be no tail to find. Start both at the head, advance one by one link and the other by two, then check if they meet. Stop if the faster pointer reaches the end.

Across 35 local calls, including the longer retrieval prompts, mean latency was 13.61 seconds and mean usage was 494.7 tokens per call (prompt plus completion). The model gave one distinct output in three trials at temperature 0 and 3 at temperature 1 on the stack question. Only one model and one machine were used.

The beginner prompt produced a C++ example for two pointers. The pirate prompt gave a general overview and largely ignored the style request. At temperature 1 one answer incorrectly placed push and pop at opposite ends of a stack. Another error in the niche questions was describing a sqrt tree as a binary search tree. The CP-Algorithms sqrt tree article describes constant-time associative range queries after O(n log log n) preprocessing.

[Additional prompts and outputs](experiments.md)

## Task 1 · How to cut the notes

| Split | Chunks from 164 articles | Minimum chars | Median | Maximum |
|---|---:|---:|---:|---:|
| Fixed, 1000 characters with 100 overlap | 1858 | 108 | 1000 | 1000 |
| Headings, merge below 300 and split near 2500 | 1124 | 62 | 1193 | 7061 |

The first fixed chunk in graph/dijkstra.md ends halfway through the word after “whether it's m”. It cuts off the explanation of the marked array. Overlap gives the next chunk some context, but a reader who sees only the first hit still misses the definition. The heading splitter keeps fenced code together, which explains the long implementation chunk in geometry/delaunay.md. The size limits are soft. A short article can also have no neighbour to merge with.

## Task 2 · Keyword search

In the three-document worked example, “negative weights” gives 0.963, 1.039 and 0.000 (rounded). Repeating “negative” helps the second document, though its extra length offsets some of that gain.

The index stores the document positions and contributions for each term. On one pass over the 20 queries, scoring took 10.62 ms/query with a direct Python loop and 0.39 ms/query with the cached contributions. The scores matched within NumPy tolerance. BM25Okapi from rank-bm25 took 9.86 ms/query and agreed on the top chunk for 17/20 queries. Its IDF convention differs. These timings exclude index construction and vary with CPU load.

### Recall@5 on the same 20 questions

| k1 / b | 0.30 | 0.50 | 0.75 | 1.00 |
|---|---:|---:|---:|---:|
| 0.9 | .775 | .775 | .775 | .775 |
| 1.2 | .775 | .775 | .775 | .825 |
| 1.5 | .775 | .775 | .775 | .825 |
| 2.0 | .758 | .775 | .825 | .775 |

Three settings tied at .825. That gain over .775 is equivalent to one additional single-answer question. The tuning and evaluation sets overlap, so a fresh set is needed before changing the default.

## Task 3 · When wording matters

| Query | Heading BM25 first relevant rank | MiniLM first relevant rank |
|---|---:|---:|
| Which end of the deque in 0-1 BFS? | 1 | 3 |
| Can graph nodes be painted with two colours? | 6 | 1 |
| Can maximal groups of mutually reachable cities form a cycle? | Outside top 10 | 10 |

The exact algorithm name helps BM25 on 0-1 BFS. “Painted with two colours” gives MiniLM enough context to find the bipartite test. For the city question, neither method puts the answer near the top. Fusion combines chunk ranks from the first 30 hits of each method with a reciprocal rank offset of 60. The dense cache key includes the model, chunk IDs and indexed text, so edits invalidate old vectors.

## Task 4 · Retrieval results

Recall counts the fraction of distinct gold articles found in the first k chunks. MRR uses only the first correct hit, giving zero if it falls outside the top ten. Several mentor questions have multiple correct articles.

### All 20 questions

| Method | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| Fixed BM25 | 0.642 | 0.733 | 0.758 | 0.775 | 0.767 |
| Heading BM25 | 0.642 | 0.758 | 0.775 | 0.842 | 0.767 |
| MiniLM | 0.600 | 0.767 | 0.808 | 0.883 | 0.757 |
| Hybrid | 0.650 | 0.733 | 0.775 | 0.925 | 0.796 |

### Ten new questions

| Method | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| Fixed BM25 | 0.800 | 0.900 | 0.900 | 0.900 | 0.850 |
| Heading BM25 | 0.900 | 0.900 | 0.900 | 0.900 | 0.900 |
| MiniLM | 0.700 | 0.900 | 0.900 | 1.000 | 0.793 |
| Hybrid | 0.800 | 0.900 | 0.900 | 1.000 | 0.863 |

[Per-question scores and top ten article paths](retrieval.csv)

### Five failures grouped by cause

**Ambiguous everyday wording (2)**

1. New question 09. “Cities” pulled BM25 towards Prim's algorithm. The key condition is mutual reachability on directed roads. Hybrid ranked the SCC article eighth.
2. Mentor 06. The word “tasks” pulled MiniLM towards scheduling. The prerequisite relation points to topological sorting. Neither single retriever found it in ten slots, but hybrid ranked it sixth.

**Competing concepts (2)**

3. New question 04. MiniLM returned Bellman–Ford first. Both deal with weighted paths, but the restriction to zero and one makes the deque rule useful.
4. Mentor 02. Both methods ranked the bipartite check first. Deciding whether new friendships connect two people calls for maintaining components with union-find.

**Notation (1)**

5. New question 06. MiniLM favoured big integers for the calculator input. The question asks about associativity, which BM25 found in expression parsing. Keeping operator names in a query rewrite could help.

## Task 5 · Plain answers versus retrieved evidence

Of 10 RAG responses, 0 included citations, 0 cited an invalid source number and 8 explicitly said the notes did not contain the answer. On five unrelated prompts the model explicitly declined 5/5. A high refusal rate also affected answerable questions. The citation check only validates source numbers. With no citations, citation faithfulness cannot be estimated.

- **Where retrieval helped.** On the linked list question, the original RAG instruction led to a refusal. Keeping the same two chunks and shortening the system instruction produced the correct one-step and two-step rule. The response still omitted its source label. This was a separate prompt check and does not change the original scores.
- **Where plain was as useful or better.** On the bridge question it identified equality as a problem. RAG refused even with the algorithm in S2.
- **Where RAG failed.** For aaaaa at index 2, the model returned 4 despite the suffix length of 3. An article hit alone cannot verify arithmetic. A short worked example would be useful here.

The 96-token cap cut off several plain answers. These comparisons describe the returned text under a tight cap. They cannot establish a general winner between plain generation and RAG.

## Reflection and mentor questions

The biggest surprise was how much the result depends on the number of chunks the tutor can read. The default hybrid method had the best MRR but lost to MiniLM at five slots. A useful next step is checking whether the precise paragraph supporting the answer appears in those slots.

1. Should repeated chunks from the same article share a single ranking slot?
2. When two different algorithms both answer a question, should either one count as full credit?
3. How should a tutor handle a correct article when its retrieved section omits a crucial condition?
