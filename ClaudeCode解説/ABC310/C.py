N = int(input())
names = set()
for _ in range(N):
    S = input()
    names.add(min(S, S[::-1]))
print(len(names))
