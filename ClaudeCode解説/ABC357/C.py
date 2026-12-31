N = int(input())
carpet = ["#"]
for _ in range(N):
    side = [s * 3 for s in carpet]
    middle = [s + "." * len(s) + s for s in carpet]
    carpet = side + middle + side
print("\n".join(carpet))
