N = int(input())
A = list(map(int, input().split()))
B = [a for a in A if a != -1]
if len(set(B)) < len(B):
    print("No")
else:
    rest = [x for x in range(1, N + 1) if x not in B]
    print("Yes")
    print(*[a if a != -1 else rest.pop(0) for a in A])
