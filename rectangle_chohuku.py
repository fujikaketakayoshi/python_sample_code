# y1, x1, a1, b1 = [0, 0, 3, 3]
# y2, x2, a2, b2 = [1, 1, 2, 2]

y1, x1, a1, b1 = [0, 0, 1, 1]
y2, x2, a2, b2 = [1, 1, 2, 2]

if max(x1, x2) < min(a1, a2) and max(y1, y2) < min(b1, b2):
    print("重複あり")
else:
    print("重複なし")
