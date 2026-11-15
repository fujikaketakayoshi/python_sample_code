class SegTreePresum:
    def __init__(self, A):
        self.n = len(A)
        self.size = 1
        while self.size < self.n:
            self.size *= 2

        self.tree = [0] * (2 * self.size)

        # 葉に初期値をセット
        for i, a in enumerate(A):
            self.tree[self.size + i] = a

        # 下から順番に区間和を構築
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[i * 2] + self.tree[i * 2 + 1]

    # A[i] を x に更新
    def update(self, i, x):
        i += self.size
        self.tree[i] = x

        while i > 1:
            i //= 2
            self.tree[i] = self.tree[i * 2] + self.tree[i * 2 + 1]

    # A[i] に x を加算
    def add(self, i, x):
        self.update(i, self.get(i) + x)

    # A[i] の値を取得
    def get(self, i):
        return self.tree[self.size + i]

    # 区間 [l, r) の合計を取得
    def query(self, l, r):
        l += self.size
        r += self.size
        res = 0

        while l < r:
            if l % 2 == 1:
                res += self.tree[l]
                l += 1

            if r % 2 == 1:
                r -= 1
                res += self.tree[r]

            l //= 2
            r //= 2

        return res

P = [5, 2, 3, 1, 1]
N = len(P)

seg = SegTreePresum(P)

print(seg.query(0, N))
print(seg.add(0, 5))
print(seg.query(0, N))