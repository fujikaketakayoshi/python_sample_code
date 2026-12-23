from collections import deque

A = [5, 3, 2, 4, 1, 6]
K = 3
N = len(A)

q = deque()
ans = []

for i in range(N):
    # 区間外になった要素を先頭から削除
    while q and q[0] <= i - K:
        q.popleft()

    # 新しい値以下の候補を末尾から削除
    while q and A[q[-1]] <= A[i]:
        q.pop()

    q.append(i)

    # 区間幅がKになったら最大値を取得
    if i >= K - 1:
        ans.append(A[q[0]])

print(ans)
# [5, 4, 4, 6]