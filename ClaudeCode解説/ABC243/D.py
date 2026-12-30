N, X = map(int, input().split())
S = input()
bits = list(bin(X)[2:])
for c in S:
    if c == "U":
        bits.pop()
    elif c == "L":
        bits.append("0")
    else:
        bits.append("1")
print(int("".join(bits), 2))
