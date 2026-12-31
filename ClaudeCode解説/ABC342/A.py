S = input()
for i, c in enumerate(S, 1):
    if S.count(c) == 1:
        print(i)
