"""Python equivalents. @ marks the same checkpoints as ~ in the Java templates."""
python=[]
def py(s,pre="a = [$] @\n"):
    python.append(pre+s.strip()+'\n')
py("""
n = $ @
visits = 0
for i in range(n):
    for j in range(n):
        visits += 1 @
print(visits)
""","")
py("""
total = 0
for i in range(len(a)):
    total += a[i] @
print(total)
""")
py("""
alias = a
alias[0] += 1 @
copy = a.copy()
copy[0] += 10 @
print(a[0])
""")
py("""
def total(a, i):
    if i == len(a):
        return 0
    x = a[i] @
    rest = total(a, i+1)
    result = x + rest @
    return result

a = [$] @
print(total(a, 0))
""","")
py("""
buf = [0]
size = 0
for x in a:
    if size == len(buf):
        buf += [0] * size @
    buf[size] = x @
    size += 1
print(buf[:size])
""")
py("""
found = -1
for i, value in enumerate(a): @
    if value == 7:
        found = i
        break
print(found)
""")
py("""
low, high, found = 0, len(a)-1, -1
while low <= high:
    mid = (low + high) // 2 @
    if a[mid] == 13:
        found = mid
        break
    if a[mid] < 13:
        low = mid + 1 @
    else:
        high = mid - 1 @
print(found)
""")
py("""
l, r = 0, len(a)-1
ok = False
while l < r:
    total = a[l] + a[r] @
    if total == 10:
        ok = True
        break
    if total < 10:
        l += 1
    else:
        r -= 1
print(ok)
""")
py("""
total, best = 0, float('-inf')
for i,x in enumerate(a):
    total += x @
    if i >= 3:
        total -= a[i-3] @
    if i >= 2:
        best = max(best, total) @
print(best)
""")
py("""
p = [0]
for x in a:
    p.append(p[-1] + x) @
print(p[4] - p[1])
""")
py("""
end = best = a[0]
for i in range(1, len(a)):
    end = max(a[i], end+a[i]) @
    best = max(best, end) @
print(best)
""")
py("""
for end in range(len(a)-1, 0, -1):
    moved = False
    for i in range(end):
        x = a[i] @
        if x > a[i+1]:
            a[i], a[i+1] = a[i+1], x @
            moved = True
    if not moved:
        break
print(a)
""")
py("""
for i in range(len(a)-1):
    m = i
    for j in range(i+1, len(a)):
        if a[j] < a[m]: @
            m = j
    a[i], a[m] = a[m], a[i] @
print(a)
""")
py("""
for i in range(1, len(a)):
    key, j = a[i], i @
    while j > 0 and a[j-1] > key:
        a[j] = a[j-1] @
        j -= 1
    a[j] = key @
print(a)
""")
py("""
def sort(a, l, r):
    if r-l < 2:
        return
    m = (l+r)//2 @
    sort(a, l, m)
    sort(a, m, r)
    b = a[l:r]
    i, j = 0, m-l
    for k in range(l, r):
        left = j == len(b) or (i < m-l and b[i] <= b[j])
        a[k] = b[i] if left else b[j] @
        if left:
            i += 1
        else:
            j += 1

a = [$] @
sort(a, 0, len(a))
print(a)
""","")
py("""
def sort(a, l, r):
    if l >= r:
        return
    p, pivot = l, a[r] @
    for j in range(l, r):
        if a[j] < pivot: @
            a[p], a[j] = a[j], a[p]
            p += 1
    a[p], a[r] = a[r], a[p] @
    sort(a, l, p-1)
    sort(a, p+1, r)

a = [$] @
sort(a, 0, len(a)-1)
print(a)
""","")
py("""
count = [0]*10
for x in a:
    count[x] += 1 @
k = 0
for v in range(10):
    for _ in range(count[v]):
        a[k] = v @
        k += 1
print(a)
""")
nodes="""class Node:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt

a = [$] @
head = None
for x in reversed(a):
    head = Node(x, head)
"""
py("""
cur, prev = head, None
while cur:
    nxt = cur.next
    cur.next = prev
    prev = cur @
    cur = nxt
while prev:
    print(prev.value, end=' ')
    prev = prev.next
""",nodes)
py("""
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next @
middle = slow.value @
print(middle)
""",nodes)
py("""
s = []
for x in a:
    s.append(x) @
while s:
    x = s.pop() @
    print(x, end=' ')
""")
py("""
from collections import deque
q = deque()
for x in a:
    q.append(x) @
while q:
    x = q.popleft() @
    print(x, end=' ')
""")
py("""
ans = [-1]*len(a)
s = []
for i,x in enumerate(a):
    while s and a[s[-1]] < x:
        j = s.pop()
        ans[j] = x @
    s.append(i) @
print(ans)
""")
py("""
freq = {}
for x in a:
    freq[x] = freq.get(x, 0) + 1 @
print(freq.get(4, 0))
""")
py("""
seen = set()
found = False
for x in a:
    need = 10 - x @
    if need in seen:
        found = True
        break
    seen.add(x)
print(found)
""")
word='word = "$" @\n'
py("""
ok = True
l, r = 0, len(word)-1
while l < r:
    ok = word[l] == word[r] @
    if not ok:
        break
    l += 1
    r -= 1
print(ok)
""",word)
py("""
pi = [0]*len(word)
for i in range(1,len(word)):
    j = pi[i-1]
    while j and word[i] != word[j]:
        j = pi[j-1] @
    if word[i] == word[j]:
        j += 1
    pi[i] = j @
print(pi)
""",word)
for order in range(3):
    calls=['    visit(a, 2*i+1)','    visit(a, 2*i+2)']
    calls.insert(order,'    print(a[i], end=" ") @')
    py('def visit(a, i):\n    if i >= len(a):\n        return\n'+'\n'.join(calls)+'\n\na = [$] @\nvisit(a, 0)','')
py("""
i = 0
while i < len(a):
    x = a[i] @
    if x == 6:
        break
    i = 2*i+1 if 6 < x else 2*i+2
print(i < len(a))
""")
py("""
for end in range(1, len(a)):
    i = end @
    while i > 0:
        p = (i-1)//2
        if a[p] >= a[i]:
            break
        a[p], a[i] = a[i], a[p]
        i = p @
print(a[0])
""")
py("""
root = {}
cur = root
for c in word:
    cur = cur.setdefault(c, {}) @
cur['end'] = True
cur = root
for c in "ca":
    cur = cur.get(c)
    if cur is None:
        break
print(cur is not None)
""",word)
graph='g = [[1,2],[3],[3,4],[4],[]]\nstart = $ @\n'
py("""
incoming = [0]*len(g)
for row in g:
    for v in row:
        incoming[v] += 1 @
print(incoming)
""",graph)
py("""
from collections import deque
d = [-1]*len(g)
d[start] = 0
q = deque([start])
while q:
    u = q.popleft() @
    for v in g[u]:
        if d[v] < 0:
            d[v] = d[u]+1
            q.append(v) @
print(d)
""",graph)
py("""
def dfs(u):
    seen.add(u) @
    print(u,end=' ')
    for v in g[u]:
        if v not in seen:
            dfs(v)
    return @

"""+graph+"""seen = set()
dfs(start)""","")
py("""
from collections import deque
incoming = [0]*len(g)
for row in g:
    for v in row:
        incoming[v] += 1
q = deque(v for v,x in enumerate(incoming) if x == 0)
order = []
while q:
    u = q.popleft()
    order.append(u) @
    for v in g[u]:
        incoming[v] -= 1 @
        if incoming[v] == 0:
            q.append(v)
print(order if len(order)==len(g) else "cycle")
""",graph)
weighted=graph+"w = [[4,1],[2],[1,7],[2],[]]\nd = [999]*len(g)\nd[start] = 0\n"
py("""
used = set()
for _ in g:
    u = min((v for v in range(len(g)) if v not in used),
            key=lambda v: d[v])
    if d[u] == 999:
        break
    used.add(u) @
    for j, v in enumerate(g[u]):
        d[v] = min(d[v], d[u]+w[u][j]) @
print(d)
""",weighted)
py("""
for _ in range(len(g)-1):
    changed = False
    for u,row in enumerate(g):
        if d[u] == 999:
            continue
        for j,v in enumerate(row):
            cost = d[u] + w[u][j]
            if cost < d[v]:
                d[v] = cost @
                changed = True
    if not changed:
        break
print(d)
""",weighted)
py("""
start = [0,1,3,4,6]
end, count = -1, 0
for i, finish in enumerate(a):
    fits = start[i] >= end @
    if fits:
        count += 1
        end = finish @
print(count)
""")
py("""
def walk(i, path):
    if i == len(a):
        print(path, end=' ')
        return
    walk(i+1, path)
    path.append(a[i]) @
    walk(i+1, path)
    path.pop() @

a = [$] @
walk(0, [])
""","")
py("""
a[0] = a[1] = 1
for i in range(2,len(a)):
    a[i] = a[i-1] + a[i-2] @
print(a[-1])
""")
py("""
dp = [0] + [7]*6
for x in range(1,7):
    for c in a:
        if c <= x:
            dp[x] = min(dp[x], 1 + dp[x-c]) @
print(-1 if dp[6] == 7 else dp[6])
""")
py("""
value = [3,4,5]
dp = [0]*6
for i, weight in enumerate(a):
    for c in range(5, weight-1, -1):
        take = value[i] + dp[c-weight]
        dp[c] = max(dp[c], take) @
print(dp[5])
""")
py("""
dp = [1]*len(a)
best = 0
for i in range(len(a)):
    for j in range(i):
        if a[j] < a[i]:
            dp[i] = max(dp[i], dp[j]+1)
    best = max(best,dp[i]) @
print(best)
""")
py("""
b = "abc"
d = [[0]*4 for _ in range(len(word)+1)]
for i in range(1,len(word)+1):
    for j in range(1,4):
        if word[i-1] == b[j-1]:
            d[i][j] = 1 + d[i-1][j-1]
        else:
            d[i][j] = max(d[i-1][j], d[i][j-1])
    # Completed prefix row @
print(d[-1][3])
""",word)
py("""
def find(x):
    while x != a[x]:
        a[x] = a[a[x]]
        x = a[x]
    return x

a = [$] @
size = [1]*5
for i,j in [(0,1),(2,3),(1,3)]:
    u, v = find(i), find(j)
    if u == v:
        continue
    if size[u] < size[v]:
        u,v = v,u
    a[v] = u @
    size[u] += size[v]
print(find(0) == find(3))
""","")
py("""
t = [0]*(len(a)+1)
for k,x in enumerate(a):
    i = k+1
    while i < len(t):
        t[i] += x @
        i += i & -i
i, total = 5, 0
while i > 0:
    total += t[i] @
    i -= i & -i
print(total)
""")
py("""
n = len(a)
t = [0]*n + a
for i in range(n-1,0,-1):
    t[i] = t[2*i]+t[2*i+1] @
total = 0
l,r = n+1,n+5
while l < r:
    if l%2:
        total += t[l] @
        l += 1
    if r%2:
        r -= 1
        total += t[r] @
    l //= 2
    r //= 2
print(total)
""")
py("""
x = 0
for item in a:
    x ^= item @
print(x)
""")

py("""
l,r = 0,len(a)
while l < r:
    m = (l+r)//2 @
    if a[m] < 5:
        l = m+1
    else:
        r = m
    width = r-l @
print(l)
""")
py("""
def down(a,i,n):
    while 2*i+1 < n:
        j = 2*i+1
        if j+1 < n and a[j+1] > a[j]:
            j += 1
        if a[i] >= a[j]:
            break
        a[i], a[j] = a[j], a[i] @
        i = j

a = [$] @
n = len(a)
for i in range(n//2-1,-1,-1):
    down(a,i,n)
for r in range(n-1,0,-1):
    a[0],a[r] = a[r],a[0] @
    down(a,0,r)
print(a)
""","")
py("""
l,r = 0,len(a)-1
while l <= r:
    p,v = l,a[r] @
    for j in range(l,r):
        if a[j] < v:
            a[p],a[j] = a[j],a[p]
            p += 1
    a[p],a[r] = a[r],a[p] @
    if p == 2:
        break
    if p < 2:
        l = p+1
    else:
        r = p-1
print(a[2])
""")
py("""
total, cols = 0,3
for r in range(len(a)//cols):
    i = r*cols+1
    total += a[i] @
print(total)
""")
py("""
def visit(u):
    state[u] = 1 @
    for v in g[u]:
        mark = state[v] @
        if mark == 1:
            return True
        if mark == 0 and visit(v):
            return True
    state[u] = 2
    return False

"""+graph+"""g[4] = [1]
state = [0]*len(g)
cycle = visit(start)
for u in range(len(g)):
    if not cycle and state[u] == 0:
        cycle = visit(u)
print(cycle)
""","")
py("""
edges = [(0,2,1),(2,3,1),(1,3,2),(3,4,2),(0,1,4),(2,4,7)]
group = list(range(len(g)))
total = 0
for u,v,cost in edges:
    x,y = group[u],group[v]
    join = x != y @
    if not join:
        continue
    for j in range(len(g)):
        if group[j] == y:
            group[j] = x
    total += cost @
print(total)
""",graph)
py("""
w = [[4,1],[2],[1,7],[2],[]]
n = len(g)
d = [[999]*n for _ in g]
for u in range(n):
    d[u][u] = 0
    for j,v in enumerate(g[u]):
        d[u][v] = w[u][j]
for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] != 999 and d[k][j] != 999:
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    row = d[start] @
print(d[start])
""",graph)
py("""
end = [4,6,9,12]
l,r = a[0],end[0]
for i in range(1,len(a)):
    if a[i] <= r:
        r = max(r,end[i])
    else:
        print(f'{l}-{r}',end=' ')
        l,r = a[i],end[i]
    width = r-l @
print(f'{l}-{r}')
""")
py("""
base,e = a
result = 1
while e > 0:
    if e%2:
        result *= base
    e //= 2
    if e > 0:
        base *= base
    state = [result,base,e] @
print(result)
""")
py("""
def generate(a,i):
    if i == len(a):
        print(a,end=' ')
        return
    for j in range(i,len(a)):
        a[i],a[j] = a[j],a[i] @
        generate(a,i+1)
        a[i],a[j] = a[j],a[i] @

a = [$] @
generate(a,0)
""","")
py("""
b = "cart"
prev = list(range(len(b)+1))
for i in range(1,len(a)+1):
    row = [i] + [0]*len(b)
    for j in range(1,len(b)+1):
        change = int(chr(a[i-1]) != b[j-1])
        row[j] = min(prev[j-1]+change, 1+min(row[j-1],prev[j])) @
    prev = row
print(prev[-1])
""")

