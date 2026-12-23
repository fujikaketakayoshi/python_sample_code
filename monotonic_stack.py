N = 10
H = [1, 9, 6, 5, 2, 7, 10, 4, 8, 3]

ans = [0] * N
stack = []

for i in range(N - 1, -1, -1):
    ans[i] = len(stack)

    while stack and stack[-1] < H[i]:
        stack.pop()

    stack.append(H[i])

print(*ans)