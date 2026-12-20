group='Foundations'
add('Big O notation','growth','Imagine opening the first notebook, scanning every notebook, or comparing every pair. Big O describes an upper bound on how the work grows as the input size n increases. We usually report the tightest useful bound. A loop that always visits n items grows linearly even on a faster laptop.|Estimate whether a solution that handles 100 records can survive a million. First choose what n means and which operation to count. Then ask what happens when n doubles.|The inner counter restarts for every outer iteration. Each of n rows does n visits. That gives n × n. Doubling n doubles both dimensions, so the work quadruples. A single scan only doubles.|Θ(n²) time · O(1) extra space. Only three counters grow in value. No grid is actually stored. A fixed lookup is Θ(1). Repeated halving takes Θ(log n) steps.|Two consecutive scans cost 2n, still linear. Two nested full scans cost n². Big O alone never specifies best or worst case. Say which one you mean.|The input doubles from 4 to 8. How many pair visits now?|64|32|Replace the inner starting value with i. Draw the triangle and derive n(n+1)/2 visits. Why is it still quadratic?','4;8;2','''
public static void main(String[] args) {
  int n = $; ~;new int[]{n,0};"Compare growth for n = "+n+"."
  long visits = 0;
  for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
      visits++; ~;new int[]{n,(int)visits};"Row "+(i+1)+", column "+(j+1)+" → "+visits+" visits."
    }
  }
  System.out.println(visits);
}''')
lesson('Arrays & indexing','array','An array is a fixed number of slots of one type. An index is the offset from the start, so slot zero comes first. In Java int[] a holds a reference to an array. Reading a[i] picks a slot directly.|Store daily scores when you know the number of days. To get the total, keep a running sum and visit each slot once.|Before iteration i, sum contains exactly the entries at positions 0 through i−1. Adding a[i] extends that promise by one. When i reaches the length, every entry has contributed once.|O(n) time · O(1) extra space. A single indexed read is O(1), but a complete total needs all n reads.|The last valid position is length−1. Using <= in the loop condition causes an out-of-bounds exception. Use long for large totals.|Which index holds the last of 7 scores?|6|7|Return the average as a decimal. Decide what the empty array should mean before dividing.','6,2,5,4,8;9,-2,0;7','''
long sum = 0;
for (int i = 0; i < a.length; i++) {
  sum += a[i]; ~i;;"Add "+a[i]+" → running sum = "+sum
}
System.out.println(sum);''')
lesson('Memory & references','array','A variable holding an array stores a way to find it. Assigning that variable to another name creates an alias. Both names can reach the same slots. A clone of a one-dimensional int array has separate slots.|Protect original prices while experimenting with a discount. Copy when changes must stay private, share when both callers should see edits.|The assignment copies the reference. Writing through alias reaches the same array. clone creates a second container, so writing into copy cannot change the original primitive values.|O(n) time and space to clone n ints. Sharing a reference takes O(1) time and extra space.|A cloned matrix still shares its inner arrays. To isolate rows, copy each row as well. Java passes the reference value into a method by value.|After b = a, does b[0]++ affect a[0]?|Yes, both names reach one array|No, assignment copies all slots|Draw two arrows for the shared case. Then write a method that changes a row in a deep copy only.','3,5,7;1,2','''
int[] alias = a;
alias[0]++; ~0;;"Edit through alias. Original starts with "+a[0]
int[] copy = a.clone();
copy[0] += 10; ~0;copy;"The separate copy now starts with "+copy[0]
System.out.println(a[0]);''')
lesson('Recursion & the call stack','array','A recursive method calls itself on a smaller problem. Each unfinished call waits in a stack frame containing its local values. The base case is the smallest problem that needs no more calls.|Sum a list by describing the answer as the current value plus the rest. This pattern is especially helpful for nested folders and trees.|The empty suffix contributes zero. If the next call correctly sums positions i+1 onward, adding position i gives the correct sum from i. The index always moves toward length.|O(n) time · O(n) call stack. An iterative total needs only a single accumulator.|An unreachable base case keeps adding stack frames. Even correct recursion may exhaust the Java stack for a very deep input.|What happens immediately after reaching the base case?|Waiting calls resume in reverse order|The answer is automatically printed|Trace [2,4,6] on paper. Write the returned value next to each waiting call.','2,4,6;8,1,3,5','System.out.println(sum(a, 0));','''
static long sum(int[] a, int i) {
  if (i == a.length) {
    return 0; ~SKIP
  }
  int x = a[i]; ~i;;"Keep "+x+" waiting. Sum the remaining slots."
  long rest = sum(a, i+1);
  long total = x + rest; ~i;;"Return "+x+" + "+rest+" = "+total
  return total;
}'''.replace(' ~SKIP',''))
lesson('Dynamic arrays & amortization','array','A dynamic array keeps a logical size and a physical capacity. When it fills, allocate a bigger array and copy the live entries. Amortized cost spreads occasional expensive work over the whole sequence.|Use this when collecting an unknown number of messages while keeping fast access by position. ArrayList offers this behaviour in Java, although its growth factor can differ.|After each append the first size cells are the original sequence plus the new item. With doubling, copies cost 1+2+4+… below 2n across n appends.|O(1) amortized append · O(n) single resize · O(n) storage. An insertion at the front still shifts the remaining items.|A zero in a spare cell is not necessarily data. Use size. Growing by one each time creates a quadratic total copy cost.|Can a single append still take linear time?|Yes, on a resize|No, amortized means every call is fast|Change the growth rule to add two slots. Count copies for 16 appends.','3,6,2,8,1;4,2,7','''
int[] buf = new int[1];
int size = 0;
for (int x : a) {
  if (size == buf.length) {
    buf = Arrays.copyOf(buf, size * 2); ~;buf;"Double capacity to "+buf.length+". Live entries = "+size
  }
  buf[size++] = x; ~size-1;buf;"Append "+x+". Size = "+size
}
System.out.println(Arrays.toString(Arrays.copyOf(buf,size)));''')
group='Search & array patterns'
lesson('Linear search','array','Check candidates one at a time and stop as soon as a value matches. Here the target is 7. Return its first index or −1 when absent.|Find the first unanswered ticket in a small unordered list. No preparation or sorting is needed.|Before each test every earlier position has failed. A match is therefore the first. If the scan ends, every position has failed.|O(n) worst case · O(1) best case and extra space. An unsuccessful search always inspects n entries.|Index zero is a valid success. Returning zero for missing values makes it impossible to tell the two cases apart.|Where is the first 7 in [5,7,7]?|Index 1|Index 2|Count all occurrences without returning early.','4,9,1,7,7;8,6,5;7,2','''
int found = -1;
for (int i=0; i<a.length; i++) {
  int value = a[i]; ~i;;"Is "+value+" equal to 7? "+(value==7?"Yes.":"Keep looking.")
  if (value == 7) {
    found = i;
    break;
  }
}
System.out.println(found);''')
lesson('Binary search','array','In sorted data the middle value tells you which half cannot contain your target. Keep the remaining candidates between low and high, including both ends. Here we search for 13.|Look up a roll number in a sorted roster. Repeated lookups can justify sorting once. An array gives direct access to the middle.|If the middle is smaller than 13, all positions to its left are also smaller. Discard them and the middle itself. The reverse case is symmetric. Each unsuccessful comparison shrinks the range.|O(log n) time · O(1) space. A million entries need at most 20 midpoint checks. Sorting first would add extra work.|Using low = mid may repeat the same interval forever. Ordinary binary search can return any matching duplicate.|Middle is 9 and the target is 13. Which range survives?|mid + 1 through high|low through mid − 1|Modify the loop to return the first matching duplicate. Keep looking left after a match.','1,3,5,7,9,11,13,15;1,4,6,9,15;13','''
int low=0, high=a.length-1, found=-1;
while (low<=high) {
  int mid=low+(high-low)/2; ~mid;;"Range "+low+"…"+high+". Compare "+a[mid]+" with 13."
  if (a[mid]==13) {
    found=mid;
    break;
  }
  if (a[mid]<13) {
    low=mid+1; ~mid;;"Too small. Move low to "+low
  } else {
    high=mid-1; ~mid;;"Too large. Move high to "+high
  }
}
System.out.println(found);''')
lesson('Two pointers','array','Start one index at each end of a sorted array. We want two different positions whose values total 10. Move a single pointer after each failed comparison.|Check whether two sorted prices exactly spend a budget. Reuse the idea for merging sorted sequences or palindrome checks.|If even the largest partner leaves the left value below 10, no remaining partner can rescue it. Discard that left value. If the sum is too large, discard the largest instead.|O(n) time · O(1) space on sorted input. Each move eliminates a candidate permanently.|Do not move both ends after a failed comparison. You might skip the only matching pair. Sorting also changes original indices.|When the total is too small, what moves?|Left pointer moves right|Right pointer moves left|Write down all pairs summing to 10 without repeating value pairs. Test duplicates.','1,2,4,6,9,12;1,3,4,6,8;2,4,5','''
int l=0,r=a.length-1;
boolean ok=false;
while(l<r){
  long sum=(long)a[l]+a[r]; ~l;;"Slots "+l+" and "+r+" → "+a[l]+" + "+a[r]+" = "+sum
  if(sum==10){ ok=true; break; }
  if(sum<10) l++;
  else r--;
}
System.out.println(ok);''')
lesson('Sliding window','bars','A window is a consecutive group of entries. To find the best total over three days, reuse the previous total. Add the incoming day and subtract the day that just left.|Track a three-day peak in visits or sales. A fixed window also handles negative numbers because its width never depends on the sum.|After processing index i, the sum includes exactly the last three values or the shorter prefix at the start. Compare only full windows. Every valid start occurs once.|O(n) time · O(1) extra space given the array. Summing each width-k window from scratch costs O(nk).|If all totals are negative, starting best at zero invents an empty winning window. Require at least three input days.|The window moves from [2,5,1] to [5,1,8]. New sum?|14|16|Return the starting day as well as the total. Break ties in favour of the earliest day.','2,5,1,8,3,2;-4,-2,-8,-1','''
long sum=0,best=Long.MIN_VALUE;
for(int i=0;i<a.length;i++){
  sum+=a[i]; ~i;;"Add "+a[i]+". Running total = "+sum
  if(i>=3){
    sum-=a[i-3]; ~i-3;;"Remove "+a[i-3]+". Window = "+sum
  }
  if(i>=2){
    best=Math.max(best,sum); ~i;;"Window ends here. Best so far = "+best
  }
}
System.out.println(best);''')
lesson('Prefix sums','array','Store a running total before every boundary. Define p[i] as the sum of the first i items. The range from index 1 up to but excluding 4 equals p[4]−p[1].|Answer many revenue queries over an unchanged list. Spend one scan preparing totals and just two reads per query.|Subtracting the shorter prefix cancels exactly the values before the requested left edge. Because p[0] is zero the same formula works at the first item.|O(n) build time and space · O(1) per range. A point edit can invalidate all later prefixes.|For an inclusive right edge r, read p[r+1]. The additional zero is intentional.|Which expression sums slots 2 through 4 inclusive?|p[5] − p[2]|p[4] − p[2]|Answer three different queries on paper, including a range of one item.','4,6,1,3,8;8,-4,3,0','''
long[] p=new long[a.length+1];
for(int i=0;i<a.length;i++){
  p[i+1]=p[i]+a[i]; ~i;;"Prefix "+(i+1)+" = "+p[i+1]
}
System.out.println(p[4]-p[1]);''')
lesson("Kadane’s algorithm",'bars','Find the highest sum of a nonempty consecutive slice. At each position decide whether to start fresh here or extend the best slice ending immediately before it.|Measure the most profitable consecutive run of daily gains and losses. The winning period may be much shorter than the whole series.|Every slice ending here either has length one or extends an earlier slice. Only the best previous ending can win that extension. A separate best remembers earlier endpoints.|O(n) time · O(1) extra space. This is dynamic programming with only the previous state retained.|Starting both totals at zero gives the wrong answer when all entries are negative. The input must contain at least one value.|Best ending was −8. The next value is 3. What is the new ending?|3|−5|Track the winning start and end positions. Compare a mixed input with an all-negative one.','-3,4,-1,2,-6,3;-8,-2,-5','''
long end=a[0],best=end;
for(int i=1;i<a.length;i++){
  end=Math.max(a[i],end+a[i]); ~i;;"Best sum ending here = "+end
  best=Math.max(best,end); ~i;;"Best anywhere so far = "+best
}
System.out.println(best);''')

group='Sorting'
base='5,2,8,1,4;2,2,1,3;1,2,3,4'
lesson('Bubble sort','bars','Compare neighbours from left to right. Swap them if the larger value comes first. One full pass carries a maximum to the far right.|Teach local comparisons and early stopping. For large general-purpose sorts prefer a library sort.|After each pair the larger candidate continues right. Each pass fixes one final position. A pass with no changes proves every adjacent pair is ordered.|O(n²) worst · O(n) best with the flag · O(1) space.|Swapping equal keys can destroy stability, the original order of equal items.|What is fixed after the first full pass?|The last position|Every position|Label equal values A and B and verify that their order survives.',base,'''
for(int end=a.length-1;end>0;end--){
  boolean moved=false;
  for(int i=0;i<end;i++){
    int x=a[i]; ~i;;"Compare "+x+" and "+a[i+1]
    if(x>a[i+1]){
      a[i]=a[i+1];
      a[i+1]=x; ~i+1;;"Move "+x+" one place right."
      moved=true;
    }
  }
  if(!moved) break;
}
System.out.println(Arrays.toString(a));''')
lesson('Selection sort','bars','Choose the smallest remaining value, place it at the front of the unsorted part, then repeat one position farther right.|Use when writes are expensive and a small number of swaps matters more than comparisons.|The prefix contains the smallest items in final order. Finding the minimum of the suffix extends this prefix without disturbing earlier choices.|Θ(n²) comparisons · O(n) swaps · O(1) space, even on sorted data.|A long swap may reverse equal keys. The standard version is unstable.|Does sorted input avoid the minimum scans?|No|Yes|Trace [2a,2b,1] and explain why a swap can reorder ties.',base,'''
for(int i=0;i<a.length-1;i++){
  int m=i;
  for(int j=i+1;j<a.length;j++){
    if(a[j]<a[m]) m=j; ~m;;"Minimum through slot "+j+" is "+a[m]
  }
  int x=a[i];
  a[i]=a[m];
  a[m]=x; ~i;;"Fix slot "+i+" at "+a[i]
}
System.out.println(Arrays.toString(a));''')
lesson('Insertion sort','bars','Sort like arranging playing cards. Lift the next card, shift larger cards right, and put the saved card into the gap.|Useful for small batches or nearly sorted runs. The first part remains sorted while new values arrive.|At the start of each pass the prefix is sorted. Shifting only strictly larger entries opens the correct gap after any ties.|O(n²) worst · O(n) best · O(1) extra space. Each shift removes one inverted pair once insertion finishes.|Save the key before shifting. During a shift two equal-looking slots may appear because the missing key is held separately.|Which input causes the most shifts for distinct values?|Descending order|Ascending order|Count shifts for [3,1,2] and list the inverted pairs.',base,'''
for(int i=1;i<a.length;i++){
  int key=a[i],j=i; ~i;;"Hold "+key+" outside the array."
  while(j>0 && a[j-1]>key){
    a[j]=a[j-1]; ~j;;"Shift "+a[j]+" right. Still holding "+key
    j--;
  }
  a[j]=key; ~j;;"Insert "+key+" in slot "+j
}
System.out.println(Arrays.toString(a));''')
lesson('Merge sort','bars','Divide a range into halves until each part has one element. Merge two sorted halves by repeatedly taking the smaller front value.|Choose predictable running time and stable ordering, for example sorting students by grade while preserving previous registration order for ties.|Each half is sorted by the smaller recursive calls. The smallest remaining value must be at one of the two fronts. Taking the left on a tie preserves stability.|Θ(n log n) time · O(n) peak extra space including temporary copies and logarithmic stack. Each level processes n entries.|Reading from the array you are overwriting can lose the next candidate. Use a snapshot and consistent half-open ranges.|Why compare just two front items?|Both halves are already sorted|The rest are all equal|Draw the split tree for five values. Count how many elements participate at each level.',base,'''
sort(a,0,a.length);
System.out.println(Arrays.toString(a));''','''
static void sort(int[] a,int l,int r){
  if(r-l<2) return;
  int m=l+(r-l)/2; ~m;;"Split ["+l+", "+r+") at "+m
  sort(a,l,m);
  sort(a,m,r);
  int[] b=Arrays.copyOfRange(a,l,r);
  int i=0,j=m-l;
  for(int k=l;k<r;k++){
    boolean left=j==b.length || (i<m-l && b[i]<=b[j]);
    a[k]=left?b[i++]:b[j++]; ~k;;"Merge "+a[k]+" from the "+(left?"left":"right")+" run."
  }
}''')
lesson('Quicksort','bars','Choose the last item as a pivot. Sweep smaller values to a region at the left, put the pivot just after that region and sort each side independently.|In-place partitioning is useful for sorting and for selecting a median without sorting both sides.|Before scan position j, items before p are smaller than the pivot and the rest already inspected are at least as large. A final swap places the pivot at a valid sorted rank.|Average O(n log n) on random distinct input · worst O(n²). Stack averages O(log n) and can reach O(n).|A fixed end pivot can produce a one-sided split on sorted or equal input. Randomisation helps with ordered inputs and three-way partitioning helps ties.|Which ranges are processed after placing a pivot?|Only positions strictly left and right|The same full range again|Turn partitioning into quickselect by recursing only toward the requested rank.',base,'''
sort(a,0,a.length-1);
System.out.println(Arrays.toString(a));''','''
static void swap(int[] a,int i,int j){
  int t=a[i]; a[i]=a[j]; a[j]=t;
}
static void sort(int[] a,int l,int r){
  if(l>=r) return;
  int p=l,v=a[r]; ~r;;"Pick pivot "+v
  for(int j=l;j<r;j++){
    if(a[j]<v) swap(a,p++,j); ~j;;"Inspected slot "+j+". Smaller region ends before "+p
  }
  swap(a,p,r); ~p;;"Pivot "+v+" is in its final position."
  sort(a,l,p-1);
  sort(a,p+1,r);
}''')
lesson('Counting sort','bars','When keys are small integers, count occurrences in buckets. Read the buckets from smallest to largest and emit each key as often as it occurred.|Sort test marks in a known small range. The example requires values from 0 to 9.|Each input adds exactly one count. Replaying counts preserves every occurrence and visiting keys in order prevents inversions.|O(n+k) time · O(k) extra space for k buckets. No comparisons between input keys are needed.|A huge sparse range wastes memory. Rebuilding only values also loses any extra information attached to each key.|What controls bucket memory?|Size of the key range|Whether input is already sorted|Adapt the method for values between −5 and 5 using an offset.',base,'''
int[] count=new int[10];
for(int x:a){
  count[x]++; ~x;count;"Bucket "+x+" now holds "+count[x]
}
int k=0;
for(int v=0;v<10;v++){
  for(int j=0;j<count[v];j++){
    a[k++]=v; ~k-1;;"Write "+v+" into the next slot."
  }
}
System.out.println(Arrays.toString(a));''')
group='Lists, stacks & queues'
node="""
static class Node {
  int value;
  Node next;
  Node(int x){ value=x; }
}
static Node build(int[] a){
  Node head=null;
  for(int i=a.length-1;i>=0;i--){
    Node n=new Node(a[i]);
    n.next=head;
    head=n;
  }
  return head;
}
"""
lesson('Linked lists & reversal','list','A node holds a value and a link to the next node. The head points to the first. Reverse a chain by changing one link at a time while remembering the untouched tail.|Reverse a sequence without allocating another list. The trace shows the reversed prefix because the rest still waits at cur.|prev heads the reversed prefix and cur heads the untouched suffix. Saving next keeps the suffix reachable when cur changes direction. At the end prev reaches every node.|O(n) time · O(1) extra for reversal. Building the example allocates n nodes. Recorded snapshots are separate from the algorithm.|Changing cur.next before saving its previous value disconnects the unprocessed chain. A cyclic input needs separate handling.|Which link must be saved before reversing it?|The current successor|The original list length|Draw the three pointers for a two-node list and repeat for an empty list.','2,5,8,3;9;1,2','''
Node cur=build(a),prev=null;
while(cur!=null){
  Node next=cur.next;
  cur.next=prev;
  prev=cur; ~0;view(prev);"Reversed prefix starts at "+prev.value
  cur=next;
}
for(Node n=prev;n!=null;n=n.next) System.out.print(n.value+" ");''',node)
lesson('Fast & slow pointers','list','Walk a linked chain at two speeds. Slow moves one link and fast moves two. In an ordinary chain fast reaches the end as slow reaches the middle.|Find a midpoint before splitting a linked list. In the related cycle test, a meeting after movement reveals a loop.|After k steps slow has moved k places and fast has moved 2k. When fast cannot take a pair of steps, slow is at index floor(n/2).|O(n) time · O(1) auxiliary space after list construction.|Guard fast before reading fast.next. This version chooses the second middle for even lengths and assumes a nonempty acyclic list.|For four nodes which index is returned?|2|1|Change the initialization to choose the first middle instead.','3,6,4,1,7;3,5,8,9;1','''
Node slow=build(a),fast=slow;
while(fast!=null && fast.next!=null){
  slow=slow.next;
  fast=fast.next.next; ~index(buildRef,slow);;"Slow = "+slow.value+", fast = "+(fast==null?"end":fast.value)
}
int middle=slow.value; ~a.length/2;;"Middle value = "+middle
System.out.println(middle);'''.replace('Node slow=build(a),fast=slow;', 'Node head=build(a),slow=head,fast=head;').replace('index(buildRef,slow)','a.length-view(slow).length'),node)
lesson('Stack · LIFO','stack','Last in, first out. Think of a pile of books. Push places one item on top. Peek reads it. Pop removes and returns it. Java ArrayDeque supports all three.|Undo a sequence of edits. Save each previous state before changing it. The most recent change is undone first.|Every push becomes the next item to leave unless another push comes first. Popping until empty reverses insertion order. The trace displays the top first.|O(1) amortized per operation · O(n) storage. Printing all n entries takes linear time.|Calling pop on an empty stack throws. Check isEmpty or choose a method with an explicit empty result.|Push 2 then 7 and pop. What leaves?|7|2|Use a stack to match brackets. Explain why a simple count fails for ([)].','3,6,2,9;4,4,1','''
Deque<Integer> s=new ArrayDeque<>();
for(int x:a){
  s.push(x); ~0;view(s);"Push "+x+" onto the top."
}
while(!s.isEmpty()){
  int x=s.pop(); ~;view(s);"Pop "+x
  System.out.print(x+" ");
}''')
lesson('Queue · FIFO','queue','First in, first out. Join at the back and leave from the front. In Java a deque works as a queue when you addLast and removeFirst.|Process print jobs or waiting customers in arrival order. Breadth-first search uses the same rule to explore by distance.|Removing the oldest pending entry preserves the arrival order of all remaining entries. New arrivals never jump ahead.|O(1) amortized per end operation · O(n) storage. Avoid shifting an array on every removal.|Using push instead of addLast changes the order. A priority queue follows a different rule entirely.|Enqueue 2 then 7. Which goes first?|2|7|Interleave two additions, one removal and another addition. Predict the queue after each.','3,6,2,9;5,3','''
Deque<Integer> q=new ArrayDeque<>();
for(int x:a){
  q.addLast(x); ~;view(q);"Join at the back → "+x
}
while(!q.isEmpty()){
  int x=q.removeFirst(); ~;view(q);"Serve the oldest item → "+x
  System.out.print(x+" ");
}''')
lesson('Monotonic stack','array','Find the next strictly greater value on the right for each item. Keep indices whose answers are still unknown. Their values decrease or stay equal from bottom to top.|For each daily temperature, find the next warmer day. Store indices so you can also compute how many days it took.|Whenever the current value exceeds the top, it is the first greater value for that pending index. An earlier greater value would have removed it already.|O(n) time despite the nested loop. Every index enters and leaves at most once. O(n) stack and output.|Popping equal values answers a different question. The example uses −1 for no greater value.|Why store indices rather than only temperatures?|To write answers in original positions|To sort the temperatures|Change the answer to the distance until the next higher value.','4,2,6,3,7;5,5,2,1','''
int[] ans=new int[a.length];
Arrays.fill(ans,-1);
Deque<Integer> s=new ArrayDeque<>();
for(int i=0;i<a.length;i++){
  while(!s.isEmpty() && a[s.peek()]<a[i]){
    int j=s.pop();
    ans[j]=a[i]; ~j;;"First greater value for "+a[j]+" is "+a[i]
  }
  s.push(i); ~i;;"Waiting indices, top first → "+s
}
System.out.println(Arrays.toString(ans));''')

group='Strings & hashing'
lesson('Hash maps & frequency','array','A hash map associates keys with values. A hash function guides a key to a bucket. Different keys can share a bucket, so equality still matters. Count how often each number appears.|Count words, votes or product IDs. The example reports the count for 4, returning zero for an unseen key.|After reading each prefix, the stored count for any key equals its occurrences so far. Reading a missing count as zero makes the first update work.|Expected O(n) time with well-distributed keys · O(k) space for k distinct keys. A lookup has no unconditional constant-time guarantee.|Do not rely on HashMap iteration order. Changing a key in a way that affects equality can break future lookups.|If two keys share a bucket are they always equal?|No, compare keys too|Yes, a bucket identifies one key|Return the first value that occurs exactly once. Explain why another scan preserves order.','4,3,4,6,4;1,2,2','''
Map<Integer,Integer> freq=new HashMap<>();
for(int i=0;i<a.length;i++){
  int x=a[i];
  freq.put(x,freq.getOrDefault(x,0)+1); ~i;;"Counts → "+freq
}
System.out.println(freq.getOrDefault(4,0));''')
lesson('Two sum with a set','array','For each number x ask if you have already seen 10−x. A hash set records distinct earlier values and makes that question inexpensive.|Find a matching pair among unsorted transactions without changing their order. Use a map from value to index if you also need positions.|Before checking x the set contains only earlier entries. A match therefore uses two different positions. Any valid pair will be detected when its later member arrives.|O(n) expected time · O(n) extra space. Two pointers need less memory when the data is already sorted.|Check before inserting, or a single 5 could appear to pair with itself. The sample assumes small integers.|Can [5] alone form 10 using two entries?|No|Yes|Return the indices of two equal numbers that sum to 10.','8,3,4,7;5;5,5','''
Set<Integer> seen=new HashSet<>();
boolean found=false;
for(int i=0;i<a.length;i++){
  int need=10-a[i]; ~i;;"Look for "+need+" in "+seen
  if(seen.contains(need)){ found=true; break; }
  seen.add(a[i]);
}
System.out.println(found);''')
def stringlesson(t,d,values,body):
    add(t,'word',d,values,'''
public static void main(String[] args){
  String word="$";
  char[] letters=word.toCharArray();
  int[] a=word.chars().toArray(); ~;;"Read "+word+" from left to right."
'''+body+'\n}')
stringlesson('Strings & palindromes','A palindrome reads the same in both directions. Compare characters at matching distances from the ends and move inward. Java String is immutable, so reading leaves it unchanged.|Check short labels or use the comparison inside a longer substring problem. Here letters are simple lowercase English characters.|Each matched pair removes two positions from consideration. A single mismatch disproves symmetry. A lone middle letter always matches itself.|O(n) time. The comparison alone needs O(1) space, while this teaching program copies characters for the trace in O(n) space.|Java char is a UTF-16 code unit. Some symbols span multiple units. Decide how to handle punctuation, case and combined characters.|How many pairs must you check in a five-letter palindrome?|2|5|Add a rule to skip spaces and compare case-insensitively.','level;hello;abba','''
  boolean ok=true;
  int l=0,r=letters.length-1;
  while(l<r){
    ok=letters[l]==letters[r]; ~l;;"Compare "+letters[l]+" with "+letters[r]+" → "+ok
    if(!ok) break;
    l++; r--;
  }
  System.out.println(ok);''')
stringlesson('KMP prefix table','A border is a proper prefix that is also a suffix. The KMP prefix table stores the longest border length for every prefix. During matching it tells you how much of a partial match can be kept.|Search a long stream for repeated patterns without restarting at every possible beginning. Build the pattern table first, then apply the same fallback to the text.|If the next letter fails, any shorter reusable match must itself be a border of the current border. Following pi[j−1] considers the next longest candidate without rescanning earlier text.|O(m) build time and space for a pattern of length m. Searching n characters adds O(n) time because fallback decreases a counter that can increase only once per input character.|A proper prefix excludes the whole word. Falling back by just one can claim letters that never matched.|What is the longest proper border of ababa?|aba|abab|Use the table to search for aba in ababa. After a match fall back to keep overlapping answers.','ababaca;aaaa;abcab','''
  int[] pi=new int[a.length];
  for(int i=1;i<a.length;i++){
    int j=pi[i-1];
    while(j>0 && letters[i]!=letters[j]){
      j=pi[j-1]; ~i;;"Mismatch. Reuse a border of length "+j
    }
    if(letters[i]==letters[j]) j++;
    pi[i]=j; ~i;;"Border lengths → "+Arrays.toString(pi)
  }
  System.out.println(Arrays.toString(pi));''')
group='Trees & heaps'
tree='8,4,12,2,6,10,14;7,3,11,1,5,9,13'
for order,when,app,quiz,answer,wrong in [
 ('Preorder',0,'Copy a tree from the root down. A parent appears before either child.','Which node appears first?','Root','Leftmost leaf'),
 ('Inorder',1,'Read a binary search tree in increasing order. Every left descendant is smaller and every right descendant is larger.','When do we visit the root?','Between the subtrees','Before both subtrees'),
 ('Postorder',2,'Compute a folder total after calculating its children. Every parent appears after its descendants.','Which node appears last?','Root','Leftmost leaf')]:
    lines=['  visit(a,2*i+1);','  visit(a,2*i+2);']
    lines.insert(when,'  System.out.print(a[i]+" "); ~i;;"Visit "+a[i]+" at slot "+i')
    lesson(order+' traversal','tree',f'A binary tree has a root and up to two children per node. This complete tree stores its nodes in level order. Children of slot i occupy 2i+1 and 2i+2. {order} uses this order → '+['node, left, right','left, node, right','left, right, node'][when]+f'.|{app}|Each call handles one node and delegates two disjoint subtrees. Calls beyond the last slot do nothing. Each existing node therefore appears once in the specified order.|O(n) time · O(h) call stack for height h. This complete tree has h = O(log n). A linked tree can be as tall as n.|An array with missing interior nodes needs explicit absence markers. This program assumes a packed tree. Sorted inorder output requires search-tree ordering.|{quiz}|{answer}|{wrong}|Predict the full output on paper. Move the print line to a different position and name the new traversal.',tree,'visit(a,0);','static void visit(int[] a,int i){\n  if(i>=a.length) return;\n'+'\n'.join(lines)+'\n}')
lesson('Binary search trees','tree','For every node, all keys in its left subtree are smaller and all keys in the right are larger. Compare 6 against the root and choose one child until a match or an absent child.|Maintain ordered records with search and range queries. This packed representation illustrates lookup in a complete tree. A linked balanced tree supports changes more naturally.|After a failed comparison the entire opposite subtree violates the required inequality. The target, if present, stays on the remaining path.|O(h) time · O(1) iterative search space. Balanced height is logarithmic. A chain of inserted sorted values in a plain tree can be linear.|Checking only the two immediate children does not validate the entire tree. Carry upper and lower bounds down every path.|At a key of 8, where can 6 be?|Left subtree|Right subtree|Insert 1 through 6 in sequence into a plain empty tree. Explain how rotations could reduce its height.',tree,'''
int i=0;
while(i<a.length){
  int x=a[i]; ~i;;"Compare 6 with "+x
  if(x==6) break;
  i=6<x?2*i+1:2*i+2;
}
System.out.println(i<a.length);''')
lesson('Binary heap & priority queue','tree','A max heap is a complete binary tree where parents are at least as large as their children. Add an item at the next slot, then exchange it with its parent while it is larger.|Select the most urgent waiting task. A root removal moves the last item to the top and pushes it down toward its larger child.|Insertion can only violate a link on the path to the root. Each exchange restores order below and moves the possible violation one level higher.|O(log n) per insertion in the worst case · O(1) peek · O(n log n) for repeated insertion. Bottom-up heap construction can achieve O(n).|A heap does not order siblings. Java PriorityQueue uses the least element first by default.|Can a smaller key appear before a larger key in another branch?|Yes|No|Remove the maximum after all insertions and restore the heap by hand.','3,7,2,9,1,8;8,6,4,2','''
for(int end=1;end<a.length;end++){
  int i=end; ~i;;"Insert "+a[i]+". Slots after "+end+" are pending."
  while(i>0){
    int p=(i-1)/2;
    if(a[p]>=a[i]) break;
    int x=a[i]; a[i]=a[p]; a[p]=x;
    i=p; ~i;;"Bubble "+x+" up to slot "+i
  }
}
System.out.println(a[0]);''')
stringlesson('Trie · prefix search','A trie is a tree of characters. From a node, the next character selects a child. Words with the same beginning share that path. An end flag distinguishes a complete word from a prefix.|Autocomplete can walk the query once and explore only the matching subtree. The program inserts the displayed word and checks the prefix ca.|After consuming i letters the current node represents exactly the first i letters. A missing edge proves no stored word shares the requested prefix.|O(L) time for L characters with fixed child arrays · up to O(26L) child slots for a new path.|Here only lowercase a to z are valid. A successful prefix walk does not guarantee a full word unless the final node is marked.|After inserting cat, is ca a prefix?|Yes|No|Insert car as well and draw which nodes are shared. Add an exact-word check.','cat;dog;car','''
  class Node { Node[] child=new Node[26]; boolean end; }
  Node root=new Node(),cur=root;
  for(int i=0;i<a.length;i++){
    int k=letters[i]-'a';
    if(cur.child[k]==null) cur.child[k]=new Node();
    cur=cur.child[k]; ~i;;"Path now spells "+word.substring(0,i+1)
  }
  cur.end=true;
  cur=root;
  for(char c:"ca".toCharArray()){
    cur=cur.child[c-'a'];
    if(cur==null) break;
  }
  System.out.println(cur!=null);''')
group='Graphs'
# Directed acyclic graph with five vertices. Edge weights are shared by the shortest-path demos.
def graph(title,desc,body,extra='',kind='graph'):
    add(title,kind,desc,'0;1',extra+'''
static int[][] g={{1,2},{3},{3,4},{4},{}};
public static void main(String[] args){
  int start=$;
  int[] a={0,1,2,3,4}; ~start;;"Start at vertex "+start+". Follow arrow directions."
'''+body+'\n}')
graph('Adjacency lists','A graph contains vertices and edges. An outgoing edge u → v lets you go from u to v. An adjacency list stores each vertex’s destinations. The program counts incoming edges for every vertex.|Represent course prerequisites. An arrow means the first course must be completed before the destination. A vertex with zero incoming edges can start immediately.|Each list contains exactly the outgoing edges of its owner. Visiting every list adds one count at the destination of each edge, including multiple edges if present.|O(V+E) time for V vertices and E edges · O(V) extra counts. A matrix uses O(V²) space but checks a particular edge directly.|For an undirected connection store both directions. Otherwise traversals may work only from one side.|What does the length of g[u] count here?|Outgoing edges|Incoming edges|Convert the drawing into a five-by-five matrix. Compare space on a graph with many isolated nodes.','''
  int[] in=new int[g.length];
  for(int u=0;u<g.length;u++){
    for(int v:g[u]){
      in[v]++; ~v;;"Edge "+u+" → "+v+". Incoming count = "+in[v]
    }
  }
  System.out.println(Arrays.toString(in));''')
graph('Breadth-first search','BFS explores all neighbours one hop away before going two hops away. A queue stores discovered vertices that still need their outgoing edges checked. Distance −1 means unseen.|Find the fewest transfers when every connection costs one step. Keep a parent array too if the actual path matters.|The queue removes vertices in nondecreasing distance order. The first path that discovers a vertex therefore uses the fewest edges. Mark on insertion to prevent repeated work.|O(V+E) time · O(V) auxiliary space with adjacency lists. Each reachable vertex enters once.|Fewest edges can cost more when edges have different prices. The BFS distances ignore weights.|When should a vertex be marked discovered?|When it enters the queue|Only after all its neighbours finish|Store the parent on discovery and reconstruct the path to 4 in reverse.','''
  int[] d=new int[g.length];
  Arrays.fill(d,-1);
  Queue<Integer> q=new ArrayDeque<>();
  q.add(start); d[start]=0;
  while(!q.isEmpty()){
    int u=q.remove(); ~u;;"Visit "+u+" at distance "+d[u]+". Queue "+q
    for(int v:g[u]) if(d[v]<0){
      d[v]=d[u]+1;
      q.add(v); ~v;;"Discover "+v+" via "+u+". Queue "+q
    }
  }
  System.out.println(Arrays.toString(d));''')
graph('Depth-first search','DFS follows one branch until there is nowhere new to go, then returns to the most recent unfinished branch. Recursive calls hold the return route.|Explore all dependencies reachable from one course. To cover disconnected regions, launch another search from each unvisited vertex.|Mark the current vertex before descending. Each new call therefore visits a previously unseen vertex. Returning resumes the first unfinished neighbour list.|O(V+E) time · O(V) visited storage and possible stack depth. Use an explicit stack for very deep paths.|The first DFS route to a vertex need not be shortest. A single visited flag alone also cannot distinguish active and finished vertices in directed cycle detection.|What happens at a dead end?|Return to the previous call|Restart from vertex zero|Write the visit order if every neighbour list is reversed.','  dfs(a,start,new boolean[g.length]);','''
static void dfs(int[] a,int u,boolean[] seen){
  seen[u]=true; ~u;;"Enter "+u+" and mark it seen."
  System.out.print(u+" ");
  for(int v:g[u]){
    if(!seen[v]) dfs(a,v,seen);
  } ~u;;"Finish "+u+" and return to the previous call."
}''')
graph('Topological sorting','Arrange tasks so every prerequisite comes first. Count incoming edges, queue all zero-count tasks, remove one and subtract its outgoing edges. This is Kahn’s algorithm.|Schedule modules in a build or plan a semester. This ordering exists exactly when the directed graph has no directed cycle.|A task with zero remaining prerequisites can safely come next. If tasks remain and none are ready, following incoming edges among them eventually repeats a vertex and reveals a cycle.|O(V+E) time · O(V) extra storage since each edge causes one decrement.|A graph can have many valid orders. Check the processed count before accepting a partial result.|Some vertices remain and the queue is empty. What must exist?|A directed cycle|An isolated ready vertex|Draw an extra edge from 4 to 0. Which tasks can now start?','''
  int[] in=new int[g.length];
  for(int[] row:g) for(int v:row) in[v]++;
  Queue<Integer> q=new ArrayDeque<>();
  for(int v:a) if(in[v]==0) q.add(v);
  List<Integer> order=new ArrayList<>();
  while(!q.isEmpty()){
    int u=q.remove();
    order.add(u); ~u;;"Order so far → "+order
    for(int v:g[u]){
      if(--in[v]==0) q.add(v); ~v;;"Remaining prerequisites for "+v+" = "+in[v]
    }
  }
  System.out.println(order.size()==a.length?order:"cycle");''')
weights='static int[][] w={{4,1},{2},{1,7},{2},{}};'
graph('Dijkstra’s algorithm','Find the cheapest paths from one source with nonnegative edge weights. Keep a best-known distance for each vertex. Relaxing an edge means replacing a cost with a cheaper route through its neighbour.|Route a delivery across roads with nonnegative travel times. This teaching version scans for the cheapest unsettled vertex. A heap speeds selection on sparse maps.|The cheapest unsettled distance is final. Any alternative path must first cross an unsettled vertex with at least that distance. Nonnegative remaining edges cannot improve it.|O(V²+E) time · O(V) extra space. With an indexed binary heap, selection and updates give O((V+E) log V).|Negative edges break the final-distance argument. Use Bellman–Ford where appropriate. The example uses 999 as infinity only for this tiny graph.|Which vertex is settled next?|Smallest tentative distance|Largest outgoing degree|Compare the fewest-hop and cheapest routes from 0 to 4. Explain why they differ.','''
  int[] d=new int[a.length];
  Arrays.fill(d,999);
  d[start]=0;
  boolean[] used=new boolean[a.length];
  for(int pass=0;pass<a.length;pass++){
    int u=-1;
    for(int v:a)
      if(!used[v] && (u<0 || d[v]<d[u])) u=v;
    if(u<0 || d[u]==999) break;
    used[u]=true; ~u;;"Settle "+u+" at cost "+d[u]
    for(int j=0;j<g[u].length;j++){
      int v=g[u][j];
      d[v]=Math.min(d[v],d[u]+w[u][j]); ~v;;"Try "+u+" → "+v+". Best cost = "+d[v]
    }
  }
  System.out.println(Arrays.toString(d));''',weights,'weighted')
graph('Bellman–Ford','Relax every edge repeatedly. A full pass can extend the best known paths by at least one more edge. The same strategy supports negative edges.|Use for costs that include rebates and for detecting a reachable negative cycle. This small example uses the same prices as Dijkstra so you can compare the work.|Without a reachable negative cycle, a shortest simple path needs at most V−1 edges. After k passes all best paths of at most k edges have been accounted for.|O(VE) time · O(V) distance space. A pass without improvements allows early exit.|Only relax from reachable vertices. For general graphs, check one additional pass for improvement to detect a reachable negative cycle. The illustrated graph is acyclic.|What does an improvement after V−1 full passes imply?|A reachable negative cycle|A disconnected positive edge|Change the weight 1 → 3 to −5. Predict the new cost to 4 from 0.','''
  int[] d=new int[a.length];
  Arrays.fill(d,999);
  d[start]=0;
  for(int k=1;k<a.length;k++){
    boolean changed=false;
    for(int u:a) if(d[u]!=999){
      for(int j=0;j<g[u].length;j++){
        int v=g[u][j],cost=d[u]+w[u][j];
        if(cost<d[v]){
          d[v]=cost; ~v;;"Pass "+k+" → cost to "+v+" falls to "+cost
          changed=true;
        }
      }
    }
    if(!changed) break;
  }
  System.out.println(Arrays.toString(d));''',weights,'weighted')

group='Greedy & backtracking'
lesson('Interval scheduling','array','Choose as many nonoverlapping activities as possible. Sort by finish time, then accept an activity whenever its start is at least the last finish. The sample pairs the displayed finish times with starts [0,1,3,4,6].|Fit the most talks into one room when every talk has equal value. Touching endpoints are allowed.|Replace the first talk of any optimal plan with the earliest finisher. It leaves at least as much room and loses no talk. Repeat on the remaining compatible talks.|O(n) scan on sorted input · O(1) extra state. Sorting arbitrary pairs first costs O(n log n).|Earliest finish does not maximise total money when talks have different values. That variant needs a different argument.|Why choose the first finisher?|It leaves the most possible room|It must have the shortest duration|Find a set of three intervals where choosing the shortest first loses.','3,4,5,7,8;1,3,4,6,9','''
int[] start={0,1,3,4,6};
int end=-1,count=0;
for(int i=0;i<a.length;i++){
  boolean fits=start[i]>=end; ~i;;"Try ["+start[i]+", "+a[i]+") → "+(fits?"take":"skip")
  if(fits){
    count++;
    end=a[i]; ~i;;"Next available time = "+end
  }
}
System.out.println(count);''')
lesson('Subsets & backtracking','array','Build decisions one position at a time. Each value can be skipped or taken. Backtracking undoes a choice before trying the next branch.|Enumerate optional features or small combinations. When a partial choice already fails a rule you can prune that branch.|Each path from root to leaf encodes exactly one binary decision per position. Removing the final choice restores the original prefix for the caller.|Θ(n × 2ⁿ) time to print every subset · O(n) working path and call stack. There are 2ⁿ leaves.|Repeated equal inputs still represent different positions. Deduplication requires an additional rule.|How many position subsets for four entries?|16|8|Modify the leaf to print only subsets totalling 5. Can you stop early when all remaining numbers are positive?','2,3,4;1,2','walk(a,0,new ArrayList<>());','''
static void walk(int[] a,int i,List<Integer> path){
  if(i==a.length){
    System.out.print(path+" ");
    return;
  }
  walk(a,i+1,path);
  path.add(a[i]); ~i;;"Choose "+a[i]+" → "+path
  walk(a,i+1,path);
  path.remove(path.size()-1); ~i;;"Undo → "+path
}''')
group='Dynamic programming'
lesson('Climbing stairs','array','Dynamic programming solves each smaller question once and stores its result. Here ways[i] counts paths to stair i with jumps of one or two. The last jump identifies which previous answer to reuse.|Count paths in a game. A top-down version caches recursive answers, while this bottom-up table fills smaller indices first.|Every path to i ends with either a one-step jump from i−1 or a two-step jump from i−2. These groups do not overlap. The one empty path to stair zero makes the formula work.|O(n) time · O(n) space. Keeping only two recent values reduces working space to O(1).|Starting at zero ways for stair zero loses paths. Larger examples need wider integers than the tiny table shown.|How many ways to climb four stairs?|5|4|Allow jumps of three too. Change the recurrence and check stair three.','0,0,0,0,0,0,0;0,0,0,0,0','''
a[0]=1;
a[1]=1;
for(int i=2;i<a.length;i++){
  a[i]=a[i-1]+a[i-2]; ~i;;"Stair "+i+" → "+a[i-1]+" + "+a[i-2]+" = "+a[i]
}
System.out.println(a[a.length-1]);''')
lesson('Minimum coins','array','Use unlimited copies of each positive denomination to make 6. For every smaller amount record the fewest coins needed. Seven is a safe impossible marker because six unit coins would already suffice.|Find a minimum-piece solution when greedy selection fails. With [1,3,4], taking 4 leaves two ones but 3+3 needs only two coins.|Removing a final coin c leaves amount x−c. If a shorter solution for that remainder existed, we could improve the original too. Try every possible last coin and take the smallest.|O(amount × coin types) time · O(amount) space.|Never add a coin larger than the current amount. Treat the impossible marker separately at the end.|For [1,3,4] and amount 6, which is optimal?|3 + 3|4 + 1 + 1|Store the winning coin per amount and walk backward to reconstruct a combination.','1,3,4;4,5;2,3','''
int[] dp=new int[7];
Arrays.fill(dp,7);
dp[0]=0;
for(int x=1;x<=6;x++){
  for(int c:a) if(c<=x){
    dp[x]=Math.min(dp[x],1+dp[x-c]); ~x;dp;"Amount "+x+", try "+c+". Best = "+(dp[x]==7?"unreachable":dp[x])
  }
}
System.out.println(dp[6]==7?-1:dp[6]);''')
lesson('0/1 knapsack','array','Each object can be packed once or skipped. The input gives weights, the values are [3,4,5], and the bag holds five units. Store the best value for every capacity from zero through five.|Select useful equipment under a weight budget. Compare taking the current item with leaving it behind.|When processing weight w, read the old result at capacity c−w. Scanning downward keeps that smaller capacity unchanged until needed, so the current object cannot be used twice.|O(nW) time · O(W) space for W capacity units. This is pseudo-polynomial because W may be large relative to its digit count.|An ascending scan can reuse the same item. Ratio-based greedy may fail because objects cannot be split.|Why visit capacities from high to low?|So a single item is counted at most once|To place heavy objects first|Add a second table that records choices. Recover the chosen item indices.','2,3,4;1,2,3','''
int[] value={3,4,5},dp=new int[6];
for(int i=0;i<a.length;i++){
  for(int c=5;c>=a[i];c--){
    int take=value[i]+dp[c-a[i]];
    dp[c]=Math.max(dp[c],take); ~c;dp;"Item "+i+", capacity "+c+". Take gives "+take+", best = "+dp[c]
  }
}
System.out.println(dp[5]);''')
lesson('Longest increasing subsequence','array','A subsequence may skip elements while keeping their order. Store the longest strictly increasing subsequence ending at each index. Look back for smaller values that can precede this one.|Identify a rising trend with interruptions. A contiguous increasing run would be a different problem.|Any optimal subsequence ending here either uses this value alone or extends one ending at a smaller earlier value. Test all such predecessors and retain the longest.|O(n²) time · O(n) space. A different method tracks minimum tails with binary search in O(n log n).|The final array entry need not end the longest subsequence. Take the maximum across endpoints.|What is the strictly increasing length of [2,2,2]?|1|3|Store predecessor indices and print one longest subsequence.','3,1,5,2,6,4,7;2,2,2','''
int[] dp=new int[a.length];
int best=0;
for(int i=0;i<a.length;i++){
  dp[i]=1;
  for(int j=0;j<i;j++){
    if(a[j]<a[i]) dp[i]=Math.max(dp[i],dp[j]+1);
  }
  best=Math.max(best,dp[i]); ~i;;"Best ending at "+a[i]+" = "+dp[i]+". Table "+Arrays.toString(dp)
}
System.out.println(best);''')
stringlesson('Longest common subsequence','Compare a word with abc. Each table cell answers how many letters two prefixes can share in order, allowing gaps. The trace shows one completed row at a time.|Understand text comparison and version differences. An actual diff also reconstructs which items were kept or removed.|Equal last letters can extend a best diagonal answer. If the letters differ, at least one end must be skipped, so take the better of the cells above and to the left.|O(mn) time and space for lengths m and n. Two rows suffice when only the length is needed.|A common substring requires consecutive letters. A subsequence permits gaps.|What is the LCS length of axbc and abc?|3|2|Trace back through the table to output matching letters rather than just the length.','axbc;acb;xyz','''
  String b="abc";
  int[][] d=new int[a.length+1][4];
  for(int i=1;i<=a.length;i++){
    for(int j=1;j<=3;j++){
      if(letters[i-1]==b.charAt(j-1))
        d[i][j]=1+d[i-1][j-1];
      else d[i][j]=Math.max(d[i-1][j],d[i][j-1]);
    } ~i-1;;"Row for "+word.substring(0,i)+" → "+Arrays.toString(d[i])
  }
  System.out.println(d[a.length][3]);''')
group='Advanced structures & bits'
lesson('Disjoint sets · union-find','array','Maintain groups that merge. Each entry initially points to itself. Find follows parent links to the representative. Union attaches the smaller group root to the larger root.|Track connectivity as roads open. The example joins 0–1, 2–3, then 1–3, leaving 4 separate.|Every member of one group reaches the same root. Changing one root joins exactly two trees. Path compression redirects a node to an ancestor without changing its group.|O(n) initialization · nearly constant amortized operations, O(α(n)), with size balancing and path compression. O(n) space.|Compare roots rather than direct parents. This structure does not handle arbitrary edge deletions by itself.|After joining 0–1 and 1–2, do 0 and 2 share a root?|Yes|Only after explicitly joining 0–2|Use a failed union to detect an undirected cycle. Explain why this does not work directly for directed cycles.','0,1,2,3,4','''
int[] size={1,1,1,1,1};
for(int[] e:new int[][]{{0,1},{2,3},{1,3}}){
  int u=find(a,e[0]),v=find(a,e[1]);
  if(u==v) continue;
  if(size[u]<size[v]){int t=u;u=v;v=t;}
  a[v]=u; ~v;;"Root "+v+" now points to "+u
  size[u]+=size[v];
}
System.out.println(find(a,0)==find(a,3));''','''
static int find(int[] a,int x){
  while(x!=a[x]){
    a[x]=a[a[x]];
    x=a[x];
  }
  return x;
}''')
lesson('Fenwick tree','array','Store partial sums in one-based slots. Slot i represents a block ending at i whose length is the smallest set bit of i. For example slot 6 covers positions 5 and 6. Slot zero is unused.|Maintain changing scores and answer prefix totals. The example builds a tree with point additions then queries the first five scores.|Adding the low bit climbs to the next covering block during an update. Subtracting it during a query removes the entire block just counted. These blocks cover the prefix without overlap.|O(log n) per addition or query · O(n) storage. Building here takes O(n log n).|Index zero never moves under i += i & -i. Convert zero-based positions before entering the loop.|Which block does one-based slot 4 store?|Positions 1 through 4|Only position 4|Use two prefix queries to get the sum from positions 2 through 5.','3,1,4,2,5,8;2,2,2,2,2','''
int[] t=new int[a.length+1];
for(int k=0;k<a.length;k++){
  for(int i=k+1;i<t.length;i+=i&-i){
    t[i]+=a[k]; ~i;t;"Add "+a[k]+" to block ending at "+i
  }
}
int sum=0;
for(int i=5;i>0;i-=i&-i){
  sum+=t[i]; ~i;t;"Read block "+i+". Sum = "+sum
}
System.out.println(sum);''')
lesson('Segment tree','array','A segment tree keeps summaries of adjacent ranges. Place n leaves at slots n through 2n−1. Each parent adds its two children. Query positions [1,5) by collecting complete blocks from both sides.|Answer range sums with point updates, or replace the combine operation with minimum. The example uses eight leaves for an evenly split tree.|A left boundary that is a right child cannot use its sibling, so take it alone. The exclusive right boundary follows the mirror rule. Move the remaining whole pairs up a level.|O(n) build · O(log n) query and point update · O(n) storage.|Treat the end as exclusive. For a minimum query the neutral value must act like positive infinity, not zero.|What is stored at the root for a sum tree?|The full sum|Only the first leaf|Change leaf 2 and recompute only its ancestors. Compare the range sum before and after.','2,3,1,5,4,6,2,1;1,1,1,1,1,1,1,1','''
int n=a.length;
int[] t=new int[2*n];
System.arraycopy(a,0,t,n,n);
for(int i=n-1;i>0;i--){
  t[i]=t[2*i]+t[2*i+1]; ~i;t;"Parent "+i+" holds "+t[i]
}
int sum=0;
for(int l=n+1,r=n+5;l<r;l/=2,r/=2){
  if(l%2==1){
    sum+=t[l++]; ~l-1;t;"Take the left block. Sum = "+sum
  }
  if(r%2==1){
    sum+=t[--r]; ~r;t;"Take the right block. Sum = "+sum
  }
}
System.out.println(sum);''')
lesson('Bit manipulation · XOR','array','An integer is a pattern of binary digits. XOR sets a bit exactly when the two input bits differ. A number paired with itself becomes zero, and pairing with zero leaves the number unchanged.|Find a lone ID when every other ID occurs twice. Reorder the expression mentally to place matching pairs together.|XOR is associative and commutative. Every pair cancels, leaving just the unmatched ID regardless of its position.|O(n) time · O(1) extra space for fixed-width integers.|Two unmatched values leave their XOR, which need not be either value. Verify the problem assumptions.|What is 9 XOR 9 XOR 4?|4|22|Show the cancellation in four binary columns. Then add another unpaired ID and predict the result.','3,5,3,7,5;2,1,2','''
int x=0;
for(int i=0;i<a.length;i++){
  x^=a[i]; ~i;;"XOR with "+a[i]+" → "+x+" (binary "+Integer.toBinaryString(x)+")"
}
System.out.println(x);''')

group='More search & sort patterns'
lesson('Lower bound','array','Find the first position where a sorted value is at least 5. The answer is a boundary, so it is allowed to equal the length. An empty range means the boundary is known.|Find where to insert 5 before existing copies or count how many entries are smaller. Two boundary searches can count equal keys.|Before l, all keys are below 5. From r onward, all are at least 5. A successful midpoint remains a possible answer and becomes r. A smaller one can be removed with its entire left side.|O(log n) time · O(1) extra space. Each iteration drops at least half of the unclassified entries, rounding down.|Returning immediately at equality can choose a later duplicate. Accessing a[l] after the loop needs a bounds check.|For [1,5,5,8], which index is the lower bound of 5?|1|2|Change one comparison to find the first value strictly greater than 5. Subtract the two boundaries.','1,3,5,5,5,8;1,2,3;6,7,9','''
int l=0,r=a.length;
while(l<r){
  int m=l+(r-l)/2; ~m;;"Test slot "+m+" within ["+l+", "+r+")"
  if(a[m]<5) l=m+1;
  else r=m;
  int width=r-l; ~m;;"New range ["+l+", "+r+") has "+width+" undecided slots."
}
System.out.println(l);''')
lesson('Heap sort','tree','Build a max heap from the last parent back to the root. Exchange the root with the last active item. Shrink the active tree and push the new root down until heap order returns.|Sort an array in place with a worst-case time guarantee. Only the active prefix is a heap. The suffix grows in sorted order.|Before extraction the root is at least as large as every active item. Its destination is therefore final. Choosing the larger child on each repair restores the parent rule at that level.|O(n) bottom-up build · O(n log n) total · O(1) extra space with iterative repair. Most nodes are near leaves and travel only a short distance in the build.|Never include the finished suffix when picking children. Heap sort is generally unstable.|Which item leaves a max heap first?|The largest|The earliest inserted|Mark the active prefix and sorted suffix after each swap. Compare the number of writes with selection sort.',base,'''
int n=a.length;
for(int i=n/2-1;i>=0;i--) down(a,i,n);
for(int r=n-1;r>0;r--){
  int x=a[0]; a[0]=a[r]; a[r]=x; ~r;;"Freeze "+x+" at slot "+r
  down(a,0,r);
}
System.out.println(Arrays.toString(a));''','''
static void down(int[] a,int i,int n){
  while(2*i+1<n){
    int j=2*i+1;
    if(j+1<n && a[j+1]>a[j]) j++;
    if(a[i]>=a[j]) break;
    int x=a[i]; a[i]=a[j]; a[j]=x; ~i;;"Move the larger child up. Active size "+n
    i=j;
  }
}''')
lesson('Quickselect','array','Find the third smallest value without sorting every item. Partition around a pivot and keep only the side containing rank 2, counting from zero.|Find a percentile or median for a one-off report when full sorted order is unnecessary.|After partitioning, exactly p−l smaller items in the active range precede the pivot. Discarding the other side cannot alter the rank we want. The pivot stays in its final position.|Expected O(n) on a random permutation of distinct values · O(n²) worst · O(1) extra space. This version uses a fixed final pivot.|Ranks are zero-based here and duplicates count separately. Many equal keys can make partitions badly unbalanced.|For the third smallest, which index is wanted?|2|3|Make a copy before partitioning if the original order matters. Compare the result with a full sort.','7,1,4,9,3,2;5,5,5,1','''
int l=0,r=a.length-1;
while(l<=r){
  int p=l,v=a[r]; ~r;;"Pivot = "+v
  for(int j=l;j<r;j++){
    if(a[j]<v){
      int x=a[p];a[p]=a[j];a[j]=x;p++;
    }
  }
  a[r]=a[p];a[p]=v; ~p;;"Pivot landed at "+p+". Want slot 2."
  if(p==2) break;
  if(p<2) l=p+1;
  else r=p-1;
}
System.out.println(a[2]);''')
lesson('Matrix traversal','array','A matrix has rows and columns. A rectangular matrix with c columns can be stored as one flat array. Row r starts after r×c entries, so the offset of column j is r×c+j.|Images, game boards and distance tables use two-dimensional positions. Here six entries represent two rows of three, and we add the entries in column 1.|Each step increases the flat index by exactly the row width. That skips the other columns without changing the selected column.|O(rows) time to read one column · O(1) extra space. Scanning the full matrix takes O(rows × columns).|Use the number of columns as the stride, even for a tall matrix. Ragged arrays with different row lengths need another representation.|A 3-column matrix starts row 1 at which slot?|3|1|Write a formula that recovers row and column from a flat position. Test it at the last index.','3,5,1,4,8,2;1,2,3,4,5,6','''
int sum=0,cols=3;
for(int r=0;r<a.length/cols;r++){
  int i=r*cols+1;
  sum+=a[i]; ~i;;"Row "+r+", column 1 → slot "+i+". Sum = "+sum
}
System.out.println(sum);''')
group='More graph algorithms'
graph('Directed cycle detection','Mark each vertex as unseen, active or finished. An edge back to an active ancestor closes a directed loop. Edges to a finished vertex can simply mean two paths converge.|Detect a circular prerequisite. This example temporarily adds an edge from 4 back to 1. The diagram shows the extra arrow.|Active vertices are the current recursion path. If v is active when u reaches it, the path from v to u followed by u → v is a cycle. A full search launches from every unseen vertex.|O(V+E) time · O(V) marks and call stack.|A single seen flag also marks completed branches. Treating every seen neighbour as an ancestor would report false cycles in a diamond.|Which edge proves a cycle during directed DFS?|An edge to an active ancestor|Any edge to a finished node|Remove the edge from 4 to 1 and predict the new outcome.','''
  g[4]=new int[]{1};
  int[] state=new int[g.length];
  boolean cycle=visit(a,start,state);
  for(int u:a) if(!cycle && state[u]==0)
    cycle=visit(a,u,state);
  System.out.println(cycle);''','''
static boolean visit(int[] a,int u,int[] state){
  state[u]=1; ~u;;"Vertex "+u+" is active."
  for(int v:g[u]){
    int mark=state[v]; ~v;;"Check "+u+" → "+v+". State "+mark
    if(mark==1) return true;
    if(mark==0 && visit(a,v,state)) return true;
  }
  state[u]=2;
  return false;
}''','cycle')
graph('Kruskal’s minimum spanning tree','Connect every vertex of an undirected weighted graph at minimum total cost. Read edges from cheapest to most expensive. Accept a link only when its ends belong to different components.|Connect buildings with cable. Here the graph uses the same edge prices as the shortest-path demo but all links work both ways. The goal is total construction cost.|For any cut between a current component and the rest, the cheapest crossing edge is safe by exchange. Inserting it into an optimal tree forms a cycle from which a no-cheaper crossing edge can be removed.|General Kruskal sorting costs O(E log E). This small program uses preordered edges and a simple O(V) component relabel per merge. Union-find makes those merges much cheaper.|A spanning tree minimises total network weight. It need not minimise the routes from one source. A disconnected graph yields a forest.|How many edges does a tree on five vertices contain?|4|5|Compare the tree cost with the cost of reaching 4 from 0. Why are the objectives different?','''
  int[][] edges={{0,2,1},{2,3,1},{1,3,2},{3,4,2},{0,1,4},{2,4,7}};
  int[] group=a.clone();
  int total=0;
  for(int[] e:edges){
    int x=group[e[0]],y=group[e[1]];
    boolean join=x!=y; ~e[1];;"Edge "+e[0]+" — "+e[1]+(join?" connects groups.":" would form a cycle.")
    if(!join) continue;
    for(int j:a) if(group[j]==y) group[j]=x;
    total+=e[2]; ~e[0];;"Add "+e[2]+". Total = "+total
  }
  System.out.println(total);''',kind='mst')
graph('Floyd–Warshall','Find shortest distances for every ordered pair. Build a table of direct costs. At each round allow one additional vertex as a possible stop between endpoints.|Precompute costs among a small dense set of cities when many future queries use different sources.|A shortest route either avoids the new stop k or splits into a route from i to k and one from k to j. Both smaller distances already permit all previous stops. The outer loop must advance k.|O(V³) time · O(V²) space. The output here shows just the requested starting row.|Use a safe infinity and avoid adding unreachable distances. Negative cycles invalidate finite shortest paths for affected pairs. A negative diagonal after processing is a warning.|Which loop must be outermost for this recurrence?|The allowed intermediate vertex|The destination|Explain how the route 0 → 2 → 3 → 4 changes the direct-route table.','''
  int n=a.length;
  int[][] d=new int[n][n];
  for(int u:a){
    Arrays.fill(d[u],999);
    d[u][u]=0;
    for(int j=0;j<g[u].length;j++) d[u][g[u][j]]=w[u][j];
  }
  for(int k:a){
    for(int i:a) for(int j:a){
      if(d[i][k]!=999 && d[k][j]!=999)
        d[i][j]=Math.min(d[i][j],d[i][k]+d[k][j]);
    }
    int[] row=d[start]; ~k;;"Allow stop "+k+" → "+Arrays.toString(row)
  }
  System.out.println(Arrays.toString(d[start]));''',weights,'weighted')
group='More problem solving'
lesson('Merge intervals','array','Sort intervals by starting value. If the next start falls inside the current range, extend the right edge. Otherwise finish the old range and start a new one. Here the input lists starts and the ends are [4,6,9,12].|Combine overlapping meeting times to find busy periods. Decide whether touching meetings count as one block before you implement the comparison.|Sorted starts mean that once a gap is found no later interval can fill it. The current end must be the maximum end among all overlapping intervals seen since the last gap.|O(n) scan after sorting · O(1) working memory excluding output. General unsorted data needs O(n log n) sorting.|Replacing the current end with a smaller nested interval end loses coverage. Use the maximum.|What is the union of [1,8] and [3,4]?|[1,8]|[1,4]|Return the length of the union for continuous time. How does inclusive integer counting change that?','1,3,7,8;1,4,6,10','''
int[] end={4,6,9,12};
int l=a[0],r=end[0];
for(int i=1;i<a.length;i++){
  if(a[i]<=r) r=Math.max(r,end[i]);
  else{
    System.out.print(l+"-"+r+" ");
    l=a[i];r=end[i];
  }
  int width=r-l; ~i;;"Current interval ["+l+", "+r+"] has width "+width
}
System.out.print(l+"-"+r);''')
lesson('Fast exponentiation','array','To compute a positive integer power, square the base and halve the remaining exponent. Whenever the exponent is odd, move one factor into a running product first.|Compute a repeated multiplier efficiently. The input shows the initial base and exponent. The trace then shows the running product, current base and remaining exponent.|The running product times the current base raised to the remaining exponent stays equal to the requested result. When the exponent reaches zero the remaining factor equals one.|O(log e) multiplications for positive exponent e · O(1) fixed-width storage. Large arbitrary-precision numbers have additional multiplication costs.|Assume a nonnegative exponent and small numbers. Java fixed-width arithmetic can overflow even when the number of steps is small.|What happens to the remaining exponent each round?|It is divided by two, rounding down|It always decreases by one|Compute 3⁵ manually using the invariant. Count how many factors enter the result.','2,7;3,5;5,2','''
int base=a[0],e=a[1],result=1;
while(e>0){
  if(e%2==1) result*=base;
  e/=2;
  if(e>0) base*=base;
  int[] state={result,base,e}; ~0;state;"Product "+result+", base "+base+", exponent "+e
}
System.out.println(result);''')
lesson('Permutations','array','Place one unused value at the next open position. Swap it into the prefix, explore the remaining positions and undo the swap before trying another candidate.|List possible visit orders for a small set of tasks. The number of possibilities grows factorially so exhaustive search soon becomes expensive.|At depth i the first i values are fixed. Every remaining value occupies position i in exactly one branch. Undoing the swap restores the choices available to the next branch.|O(n × n!) time including printing each arrangement · O(n) recursion stack excluding output.|Duplicate values can produce repeated arrangements even if their indices differ. Track choices separately at each depth to avoid repeats.|How many orderings for four distinct items?|24|16|Compare the decision tree for subsets with the decision tree for permutations of three values.','1,2,3;3,4','generate(a,0);','''
static void generate(int[] a,int i){
  if(i==a.length){
    System.out.print(Arrays.toString(a)+" ");
    return;
  }
  for(int j=i;j<a.length;j++){
    int x=a[i];a[i]=a[j];a[j]=x; ~i;;"Choose "+a[i]+" for slot "+i
    generate(a,i+1);
    x=a[i];a[i]=a[j];a[j]=x; ~i;;"Restore the branch at slot "+i
  }
}''')
lesson('Edit distance','array','How many single-character inserts, removals or replacements turn one word into another? Use one row per prefix of the source. Here the array stores character codes for cat or cut and the goal is cart.|Rank spelling corrections. A missed letter and a wrong letter each cost one in this simplified model.|Matching final characters add no cost to the diagonal. Otherwise the last edit must be an insertion, deletion or replacement. Compare those three predecessor costs and add one.|O(mn) time · O(n) working rows for source length m and target length n. Saving all rows would allow reconstructing the edit sequence.|Initialize the empty source with insertion counts and the empty target with deletion counts. Swapping neighbours is not one of these three edits.|How many edits transform cat into cart?|1|2|Add a full table and trace a cheapest sequence backward from the final cell.','99,97,116;99,117,116','''
String b="cart";
int[] prev={0,1,2,3,4};
for(int i=1;i<=a.length;i++){
  int[] row=new int[5];
  row[0]=i;
  for(int j=1;j<=4;j++){
    int change=a[i-1]==b.charAt(j-1)?0:1;
    row[j]=Math.min(prev[j-1]+change,1+Math.min(row[j-1],prev[j])); ~j;row;"Read "+(char)a[i-1]+" against "+b.charAt(j-1)+". Cost "+row[j]
  }
  prev=row;
}
System.out.println(prev[4]);''')

