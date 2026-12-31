N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
if A == B:
    print("Yes")
else:
    l, r = 0, N - 1
    while A[l] == B[l]:
        l += 1
    while A[r] == B[r]:
        r -= 1
    a, b = A[l:r + 1], B[l:r + 1]
    if b == a[1:] + a[:1] or b == a[-1:] + a[:-1]:
        print("Yes")
    else:
        print("No")
