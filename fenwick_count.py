A = [3, 1, 4, 1, 5, 9, 2, 6]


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



for a in A:
    add(a, 1)

print(prefix_sum(4))    # 5：4以下の要素数
print(prefix_sum(3))    # 4：4未満の要素数
print(range_sum(3, 6))  # 4：3以上6以下の要素数
print(range_sum(5, 9))  # 3：5以上の要素数
print(range_sum(1, 1))  # 2：1の出現回数