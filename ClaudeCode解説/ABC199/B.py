N = int(input())
A = map(int, input().split())
B = map(int, input().split())
print(max(0, min(B) - max(A) + 1))
