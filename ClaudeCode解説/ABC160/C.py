K, N = map(int, input().split())
A = list(map(int, input().split()))
gaps = [A[i + 1] - A[i] for i in range(N - 1)]
gaps.append(K - A[-1] + A[0])  # 1周まわる部分
print(K - max(gaps))
