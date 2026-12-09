N = 10

for S in range(1 << N):
    idx = []
    for i in range(N):
        if (S >> i) & 1:
            # print(i, bin(S >> i), (S >> i) & 1)
            idx.append(i)
    print(f'S={S:0{N}b}, idx={idx}')