S = input()
T = input()
n = len(T)


def match(a, b):
    return a == b or a == "?" or b == "?"


front = [True] * (n + 1)
for i in range(n):
    front[i + 1] = front[i] and match(S[i], T[i])
back = [True] * (n + 1)
shift = len(S) - n
for i in range(n - 1, -1, -1):
    back[i] = back[i + 1] and match(S[shift + i], T[i])
for x in range(n + 1):
    print("Yes" if front[x] and back[x] else "No")
