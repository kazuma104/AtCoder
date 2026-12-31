A, B, K = map(int, input().split())
x = min(A, K)
A -= x
K -= x
B -= min(B, K)
print(A, B)
