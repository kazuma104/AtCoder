N, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
possible = {A[0], B[0]}  # X_i としてできる値
for a, b in zip(A[1:], B[1:]):
    possible = {x for x in (a, b) if any(abs(x - p) <= K for p in possible)}
print("Yes" if possible else "No")
