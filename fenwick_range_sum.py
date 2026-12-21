A = [3, 1, 4, 1, 5, 9, 2, 6]

# Fenwick Tree (BIT) - 1-indexed
size = len(A)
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


# 初期値の登録
for i, a in enumerate(A, 1):
    add(i, a)

print(prefix_sum(4))    # 9
print(range_sum(3, 5))  # 10
print(range_sum(1, 8))  # 31

# 位置3の値に10を加算
add(3, 10)

print(range_sum(3, 5))  # 20