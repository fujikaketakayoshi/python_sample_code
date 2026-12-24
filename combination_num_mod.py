N = 2 * 10 ** 5 - 1
K = 2

MOD = 998244353

def comb(n, k):
    if k < 0 or k > n:
        return 0

    k = min(k, n - k)
    # nCk = n(n-1)...(n-k+1) / 1x2...xk
    a = 1 # 分母側
    b = 1 # 分子側
    for i in range(k):
        a = a * (n - i) % MOD 
        b = b * (i + 1) % MOD

    return a * pow(b, -1, MOD) % MOD

print(comb(N - 1, K - 1))