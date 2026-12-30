N, S = map(int, input().split())
A = list(map(int, input().split()))
R = S % sum(A)
ans = "No"
total = 0
left = 0
B = A + A
for x in B:
    total += x
    while total > R:
        total -= B[left]
        left += 1
    if total == R:
        ans = "Yes"
        break
print(ans)
