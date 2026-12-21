A = [3, 1, 4, 2]


# Fenwick Tree (BIT) - 1-indexed
size = max(A)
bit = [0] * (size + 1)

# 位置iにxを加算
def add(i, x):
    while i <= size:
        bit[i] += x
        i += i & -i

# [1, i] の累積和
def prefix_sum(i):
    res = 0
    while i > 0:
        res += bit[i]
        i -= i & -i
    return res

# [l, r] の区間和（両端を含む）
def range_sum(l, r):
    return prefix_sum(r) - prefix_sum(l - 1)


ans = 0

for i, a in enumerate(A):
    ans += i - prefix_sum(a)
    add(a, 1)

print(ans)  # 3