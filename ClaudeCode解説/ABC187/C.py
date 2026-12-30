N = int(input())
S = {input() for _ in range(N)}
answer = "satisfiable"
for s in S:
    if "!" + s in S:
        answer = s
        break
print(answer)
