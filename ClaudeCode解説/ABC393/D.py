N = int(input())
S = input()
q = []
for i, c in enumerate(S):
    if c == "1":
        q.append(i - len(q))
s = q[len(q) // 2]
print(sum(abs(x - s) for x in q))
