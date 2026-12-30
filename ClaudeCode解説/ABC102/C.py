N = int(input())
A = list(map(int, input().split()))
B = sorted(a - i for i, a in enumerate(A, start=1))
b = B[N // 2]  # 中央値
print(sum(abs(x - b) for x in B))
