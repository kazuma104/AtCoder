A, B, C, D = map(int, input().split())
x = B * C
y = D * A
if x > y:
    print("TAKAHASHI")
elif x < y:
    print("AOKI")
else:
    print("DRAW")
