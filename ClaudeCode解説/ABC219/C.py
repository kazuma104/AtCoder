X = input()
table = str.maketrans(X, "abcdefghijklmnopqrstuvwxyz")
N = int(input())
names = [input() for _ in range(N)]
names.sort(key=lambda s: s.translate(table))
print("\n".join(names))
