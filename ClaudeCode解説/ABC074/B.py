N = int(input())
K = int(input())
x = map(int, input().split())
print(sum(2 * min(v, K - v) for v in x))
