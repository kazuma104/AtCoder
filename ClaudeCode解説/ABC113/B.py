N = int(input())
T, A = map(int, input().split())
H = list(map(int, input().split()))
print(min((abs(1000 * (T - A) - 6 * h), i + 1) for i, h in enumerate(H))[1])
