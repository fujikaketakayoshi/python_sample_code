def permutation_num(n, k):
	if k > n:
		return 0
	result = 1
	for i in range(n, n - k, -1):
		result *= i
	return result


N = 8
K = 8

print(permutation_num(N, K))
