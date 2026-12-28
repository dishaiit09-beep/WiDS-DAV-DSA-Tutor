# Plain LLM vs RAG

Qwen2.5-0.5B-Instruct Q4_K_M · BM25 · two chunks · temperature 0 · up to 96 new tokens per answer. Truncated answers are shown as returned. See the [report](../reports/week1.md) for the source and evaluation method.

Of 10 RAG responses, 0 included citations, 0 cited an invalid source number and 8 explicitly said the notes did not contain the answer.

## 1. My linked list traversal never ends. How can two pointers confirm a cycle without storing visited nodes?

**Reference** — Move one pointer by one link and the other by two. A meeting after moving means a cycle. If the fast pointer reaches the end, there is no cycle.

### Plain model

~~~text
To confirm a cycle in a linked list without storing visited nodes, you can use two pointers, one starting at the head of the list and the other starting at the tail of the list. Here's how you can do it:

1. **Initialize Two Pointers**: Start both pointers at the head of the list.

2. **Move the Head Pointer**: Move the head pointer to the next node in the list.

3. **Move the Tail Pointer**: Move the tail pointer
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `others/tortoise_and_hare.md#1` · Proposed algorithm > Step 1: Presence of the cycle
- [S2] `others/tortoise_and_hare.md#4` · Why does it work > Step 2: Starting point of the cycle

Citations found [] · Invalid [] · Refusal True

**Verdict** — Both fail. The plain response contradicts itself about the starting positions. The retrieved first chunk gives both speeds, so the refusal is unnecessary. A shorter system instruction recovered the algorithm in a separate trial.

## 2. How can my stack return its current minimum in constant time even after I pop the smallest item?

**Reference** — Store each value alongside the minimum up to that entry. Popping exposes the previous minimum, so all three operations take constant time.

### Plain model

~~~text
To ensure that your stack returns its current minimum in constant time, you need to implement a stack that uses a data structure that allows for efficient retrieval of the minimum element. One common approach is to use a min-heap, which is a data structure that supports efficient insertion and deletion of elements while maintaining the min-heap property.

Here's a step-by-step explanation of how to implement a min-heap in C++:

1. **Define the Min-Heap Class**: Create
~~~

### With notes

~~~text
To achieve the same operations with a queue, we can modify the queue to store only the elements that are needed to determine the minimum. This way, we can add elements at the end and remove them from the front, while maintaining the same asymptotic behavior for adding and removing elements from the queue.
~~~

- [S1] `data_structures/stack_queue_modification.md#1` · Stack modification
- [S2] `data_structures/stack_queue_modification.md#2` · Queue modification (method 1)

Citations found [] · Invalid [] · Refusal False

**Verdict** — Both miss the requirement. A heap does not guarantee constant-time stack operations. The retrieved answer describes a queue even though S1 explains the minimum stack.

## 3. Can I draw a connected undirected graph with four odd degree vertices in one stroke, tracing every edge exactly once?

**Reference** — No. An Euler walk has either zero or two odd degree vertices. Every internal visit pairs an arrival with a departure.

### Plain model

~~~text
To determine if it is possible to draw a connected undirected graph with four odd degree vertices in one stroke, tracing every edge exactly once, we need to analyze the properties of such a graph and the constraints given.

1. **Understanding Odd Degree Vertices**: An odd degree vertex means that the vertex has an odd number of edges connected to it. For a graph to be connected, it must have at least two vertices that are connected to each other. Therefore, a graph with
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `graph/euler_path.md#0` · Introduction + Algorithm
- [S2] `graph/euler_path.md#2` · Implementation + Implementation > Practice problems: (part 1)

Citations found [] · Invalid [] · Refusal True

**Verdict** — Neither gives the required no. The plain response runs out of space defining odd degree. S1 gives the parity condition, so refusing is a missed opportunity.

## 4. Campus paths cost either zero or one. In 0-1 BFS which end of the deque should I use for each cost and why?

**Reference** — After a successful relaxation put a zero edge destination at the front and a unit edge destination at the back. This keeps the current distance ahead of the next distance.

### Plain model

~~~text
In 0-1 BFS, you should use the end of the deque for each cost that is 0. This is because in 0-1 BFS, you are exploring all possible paths from the start node, and you are only interested in the paths that end at the current node. If you were to use the end of the deque for each cost that is 1, you would be exploring all possible paths from the start node, but you would not be interested in
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `graph/01_bfs.md#2` · Algorithm (part 2)
- [S2] `graph/min_cost_flow.md#0` · Introduction + Algorithm

Citations found [] · Invalid [] · Refusal True

**Verdict** — RAG is safer here, but still incomplete. The plain response does not distinguish the front for cost zero from the back for cost one. S1 contains the deque rule.

## 5. My sparse table uses two overlapping blocks for range minimum. Why does the same trick give a wrong range sum?

**Reference** — Minimum is idempotent, so processing an element twice is harmless. Addition counts the overlap twice. For sums combine disjoint blocks.

### Plain model

~~~text
When dealing with a sparse table that uses two overlapping blocks for range minimum, the issue you're encountering is due to the way the blocks are indexed and the way the range sum is computed. Let's break down the problem and the solution step by step.

### Problem Setup

1. **Sparse Table**: A sparse table is a data structure that stores only the non-zero elements of a larger table. In this case, the larger table is the full range of values.

2.
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `data_structures/sparse-table.md#4` · Range Minimum Queries (RMQ)
- [S2] `graph/lca_farachcoltonbender.md#3` · Algorithm (part 3)

Citations found [] · Invalid [] · Refusal True

**Verdict** — Neither explains the double counting. The plain answer talks about indexing, while RAG refuses. Retrieving the sparse table section on idempotence would help.

## 6. My calculator evaluates 2^3^2 as 64 instead of 512. When should I pop an equal priority operator?

**Reference** — Pop on equal precedence only if the incoming operator is left associative. Exponentiation is right associative, so defer the first power and compute 2^(3^2).

### Plain model

~~~text
When you encounter an expression like \(2^3^2\), it's important to understand the order of operations (PEMDAS: Parentheses, Exponents, Multiplication and Division, Addition and Subtraction) and the concept of "pop" operators. The order of operations is crucial because it determines the sequence in which operations are performed.

In the expression \(2^3^2\), the exponentiation is performed first, followed by the multiplication. The order of
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `string/expression_parsing.md#6` · Right-associativity (part 2)
- [S2] `string/expression_parsing.md#5` · Right-associativity (part 1)

Citations found [] · Invalid [] · Refusal True

**Verdict** — Neither explains when to pop. The plain answer repeats the order of operations. Both retrieved sections concern right associativity, so the model could have answered from the notes.

## 7. For the string aaaaa what does the Z-function store at zero based index 2, and why?

**Reference** — It stores 3. The suffix starting at index 2 is aaa and all three characters match the prefix. The match ends at the string boundary.

### Plain model

~~~text
The Z-function is a data structure used in string matching algorithms, particularly in the context of the Knuth-Morris-Pratt (KMP) algorithm. It is used to find the longest prefix match between two strings. The Z-function is a table that stores the Z-values for each possible prefix of the string, where the Z-value at index \(i\) is the number of times the substring from the start of the string up to the \(i\)-th character matches
~~~

### With notes

~~~text
The Z-function for the string "aaaaa" at zero-based index 2 is 4. This is because the longest string that is a prefix of "aaaaa" and a prefix of the suffix of "aaaaa" starting at position 2 is "aaaaa".
~~~

- [S1] `string/z-function.md#0` · Introduction + Examples
- [S2] `string/z-function.md#2` · Efficient algorithm to compute the Z-function (part 1)

Citations found [] · Invalid [] · Refusal False

**Verdict** — The plain answer is vague and the retrieved answer is demonstrably wrong. At index 2 only three characters remain. A match of four is impossible even before checking the prefix.

## 8. In a DFS bridge test why would low[child] >= tin[parent] incorrectly flag an edge when the two values are equal?

**Reference** — Equality means the child subtree can reach the parent by another edge. Removing the tree edge still leaves a route. A bridge needs strict inequality low[child] > tin[parent].

### Plain model

~~~text
In a Depth-First Search (DFS) bridge test, the `low[child] >= tin[parent]` condition is used to determine whether an edge is a bridge. This condition is incorrect when the two values `low[child]` and `tin[parent]` are equal, because it would imply that the edge is a bridge, which is not the case.

Here's a detailed explanation of why this condition is incorrect:

1. **Definition of DFS Bridge**:
   -
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `graph/bridge-searching.md#2` · Implementation
- [S2] `graph/bridge-searching.md#1` · Algorithm

Citations found [] · Invalid [] · Refusal True

**Verdict** — The plain model at least recognizes equality as a problem, but gives no reason. RAG misses the explanation in S2. The back edge to the parent supplies an alternate route.

## 9. I grouped cities that can all reach one another via one way roads. Can the graph between these maximal groups still have a directed cycle?

**Reference** — No. A cycle would let every group on it reach every other group, so their union would be a single strongly connected component. The condensation graph is acyclic.

### Plain model

~~~text
To determine if the graph between the maximal groups of cities that can all reach one another via one way roads can still have a directed cycle, we need to analyze the structure of the graph and the properties of the maximal groups.

1. **Understanding the Graph Structure**: The graph is a directed graph where each city is a vertex and there is a directed edge from city \(A\) to city \(B\) if and only if city \(A\) can reach city \(B\) via
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `graph/mst_prim.md#0` · Introduction
- [S2] `graph/bridge-searching.md#0` · Introduction

Citations found [] · Invalid [] · Refusal True

**Verdict** — RAG appropriately declines to answer from two irrelevant articles. The plain answer restates the question. The missing concept is the condensation graph, so this is a retrieval failure.

## 10. How can Manacher handle both odd and even length palindromes with a single odd radius routine?

**Reference** — Insert a separator outside the alphabet between characters and at both ends. Original characters represent odd centers and separators represent even centers. Run the odd routine and map the radii back.

### Plain model

~~~text
Manacher's algorithm is a powerful tool for finding palindromic substrings in a string. It can handle both odd and even length palindromes with a single odd radius routine. Here's how it works:

### Manacher's Algorithm

Manacher's algorithm is a dynamic programming approach that finds the longest palindromic substring in a string. It works by maintaining a palindrome track and expanding it outward from the center of the string. The algorithm is designed to
~~~

### With notes

~~~text
I couldn't find this in my notes.
~~~

- [S1] `string/manacher.md#7` · Working with parities
- [S2] `string/manacher.md#0` · Statement + More precise statement

Citations found [] · Invalid [] · Refusal True

**Verdict** — Neither reaches the separator trick. The plain model mentions expanding around a center. The retrieved model refuses even though S1 explicitly covers both parities.
