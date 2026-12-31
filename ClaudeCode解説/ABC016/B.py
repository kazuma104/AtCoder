A, B, C = map(int, input().split())
plus = A + B == C
minus = A - B == C
if plus and minus:
    print("?")
elif plus:
    print("+")
elif minus:
    print("-")
else:
    print("!")
