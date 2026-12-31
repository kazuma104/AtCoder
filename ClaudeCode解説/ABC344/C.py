input()
A = list(map(int, input().split()))
input()
B = list(map(int, input().split()))
input()
C = list(map(int, input().split()))
input()
X = list(map(int, input().split()))
AB = {a + b for a in A for b in B}
sums = {x + c for x in AB for c in C}
print("\n".join("Yes" if x in sums else "No" for x in X))
