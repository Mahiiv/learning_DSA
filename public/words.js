const words = Object.fromEntries(
  `
Algorithm|A finite set of steps for turning an input into a result. A recipe for solving one kind of problem.
Data structure|A way of arranging information to make certain operations cheap. An array favours indexing, a queue favours arrival order.
Input size · n|The quantity that grows in the problem. It might be the number of items, letters or nodes. A graph often needs two sizes, V and E.
Index|A numbered position. Counting from zero makes the third item index 2.
Assignment|Store a value under a name. With x = x + 1, read the old x on the right before updating x.
Iteration|One trip through the body of a loop. A loop may finish without a single iteration.
Condition|A true or false test that decides which instructions run next.
Function / method|A reusable block of instructions. Arguments go in and a return value can come back.
Parameter|The name a function uses for a supplied value. In f(x), x is a parameter. In f(3), 3 is an argument.
Return|End the current function call and optionally give a value to its caller.
Mutable|Capable of changing in place. Lists in Python and arrays in Java are mutable.
Array|A row of indexed slots. A Java array has a fixed length. Python lists support growth.
Reference|A value through which code can reach an object. Two names can refer to the same object.
Time complexity|How the amount of work grows with the input. Count comparisons or visits before worrying about seconds.
Auxiliary space|Extra memory used during a procedure. Include waiting calls on the call stack. State whether output is included.
Big O · O|An eventual upper bound up to a fixed multiplier. A linear scan is also O(n²), but O(n) is more informative.
Big Omega · Ω|An eventual lower bound up to a constant. Inspecting every item costs at least linear work.
Big Theta · Θ|A tight growth bound from above and below. Three scans over n items take Θ(n).
Logarithm|How many times a base must multiply to reach a value. With base two, 8 becomes 4, then 2, then 1 in three halvings.
Amortized cost|A bound on total work spread over a sequence. An expensive resize can be rare enough to keep average cost per append small.
Invariant|A statement that remains true at a chosen point in each iteration. Use it to explain why a loop works.
Base case|The simplest input for which a recursive function returns without another call.
Recursion|Reduce a problem to a smaller instance of itself and use its result.
Stack frame|The local state of one unfinished function call, including where to resume.
Divide and conquer|Split into smaller parts, solve them and combine the answers. Merge sort is a classic example.
Half-open range|[l,r) includes l but excludes r. Its length is r−l.
Sentinel|A reserved value that marks a special situation, such as −1 for a missing array index.
Stable sort|Preserves the input order of items with equal sorting keys.
In-place|Reuses the original storage. Always check whether recursion adds extra stack memory.
Pivot|A value used to divide a range into smaller and larger groups.
Partition|Rearrange entries into groups around a rule. The groups themselves need not be sorted.
Two pointers|Two moving positions that narrow a search or keep track of a range.
Sliding window|A consecutive region whose contents change as one or both ends move.
Prefix|An initial part of a sequence. The first three letters of trace are tra.
Suffix|An ending part of a sequence. The last three letters of trace are ace.
Subarray|A consecutive block of array positions. No skipping.
Subsequence|Items taken in original order, with skipping allowed.
Node|A unit in a structure, often holding both a value and links.
Pointer|A way to identify a location or object. In array problems it can simply mean an index.
Linked list|A chain of nodes connected through next references.
Doubly linked list|A chain where each node stores both next and previous links. Removal is constant time when the node is already known.
LIFO|Last in, first out. The most recent item is on top of the stack.
FIFO|First in, first out. The earliest arrival leaves the queue first.
Deque|Double-ended queue. Add or remove at either end.
Hash map|Stores associated keys and values. A set stores membership without a separate value.
Collision|Two distinct keys choose the same bucket. A map still has to compare the keys.
Tree|A connected undirected graph without cycles. Choosing a root gives parent and child relationships.
Leaf|A tree node with no children.
Height|The longest downward path measured in edges here. A single node has height zero.
Balanced tree|A tree whose height stays small relative to its size. Specific structures enforce different balance rules.
Heap|A complete tree with a parent-child ordering rule. The root exposes the smallest or largest element.
Trie|A tree of prefixes. Edges represent the next symbol.
Graph|Vertices connected by edges. Edges can have a direction, a cost, both or neither.
Adjacency|Two vertices are adjacent when an edge connects them. Direction matters for outgoing neighbours.
Vertex|A graph location, sometimes called a node. V commonly counts the vertices.
Edge|A connection between vertices. E commonly counts the edges.
Weight|A value attached to a connection, such as distance or travel time. In ML it can mean a learned multiplier.
Path|A route through connected vertices. Its cost usually sums the edge weights.
Cycle|A route that returns to its starting vertex without repeating intermediate vertices.
DAG|Directed acyclic graph. Arrows never lead back around a directed cycle.
Indegree|The number of arrows pointing into a vertex.
Traversal|A systematic visit to the items in a structure.
Relaxation|Check whether a route through a neighbour improves a known distance and update it if it does.
Greedy choice|Commit to one local choice at a time. Correctness needs a reason why this cannot spoil the best overall result.
Backtracking|Try a choice, explore what follows, undo it, then try the next option.
Pruning|Skipping a branch once you know it cannot provide a needed answer.
Dynamic programming · DP|Solve repeated smaller problems once and reuse the answers.
Memoization|Cache answers as recursive calls request them.
Tabulation|Fill a table in dependency order so the answers a cell needs are already available.
Recurrence|A rule expressing one answer using smaller answers. For steps, ways[i] = ways[i−1] + ways[i−2].
Bit|A binary digit, either 0 or 1. Eight bits form a byte.
XOR|A bitwise operation that outputs 1 exactly where the two input bits differ.
Tensor|An array with one or more dimensions, or a scalar in the zero-dimensional case. Shape lists the length of each axis.
Model|A learned mapping from inputs to outputs. Training changes its adjustable numbers.
Label|A target supplied for a training example, such as the correct class.
Feature|One measurable clue supplied to a model, such as the distance of a trip.
Parameter in ML|An adjustable number learned during training. A hyperparameter is a setting such as learning rate.
Epoch|One pass over the training set.
Batch|A group of examples processed together.
Loss|A number measuring how badly a prediction missed the target according to a chosen rule.
Derivative|A local rate of change. It estimates how much the output will change for a very small change to one input.
Gradient|A vector of derivatives, one for each adjustable input.
Optimizer|A rule for changing weights using information such as gradients. Examples include SGD and Adam.
Inference|Using trained parameters to compute an output.
ReLU|An activation that keeps positive inputs and returns zero otherwise.
Logit|An unnormalized score before converting to probabilities.
Embedding|A list of learned numbers used to represent something such as a word or document.
LLM|Large language model. Many modern LLMs train by predicting tokens in context.
Attention|Combine information across positions using weights computed from the current input.
Token|A unit of model input such as a word fragment, punctuation mark or byte.
Context window|How many tokens the model can work with in a request under its configured limits.
RAG|Retrieval-augmented generation. Find relevant evidence and give it to a generator when answering.
Hallucination|A generated claim that sounds plausible but is unsupported or false.
ANN|In vector search, approximate nearest neighbours. In other contexts it may mean artificial neural network.
LoRA|Low-rank adaptation. Train small matrix factors to modify a larger frozen model.
`
    .trim()
    .split("\n")
    .map((s) => s.split("|")),
);
