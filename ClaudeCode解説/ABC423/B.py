N = int(input())
L = input().split()
P = [i for i in range(N) if L[i] == "1"]
print(P[-1] - P[0] if P else 0)
