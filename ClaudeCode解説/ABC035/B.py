S = input()
T = int(input())
x = S.count("R") - S.count("L")
y = S.count("U") - S.count("D")
d = abs(x) + abs(y)
q = S.count("?")
if T == 1:
    print(d + q)
elif q <= d:
    print(d - q)
else:
    print((q - d) % 2)
