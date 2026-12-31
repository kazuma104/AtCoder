S = input()
N = int(input())
value = int(S.replace("?", "0"), 2)
if value > N:
    print(-1)
else:
    for i, c in enumerate(S):
        bit = 1 << (len(S) - 1 - i)
        if c == "?" and value + bit <= N:
            value += bit
    print(value)
