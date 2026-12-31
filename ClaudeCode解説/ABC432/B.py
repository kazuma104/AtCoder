S = sorted(input())
for c in S:
    if c != "0":
        S.remove(c)
        print(c + "".join(S))
        break
