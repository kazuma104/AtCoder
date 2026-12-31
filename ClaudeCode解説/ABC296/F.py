def parity(P):  # 並べ替えに必要な入れかえの回数の偶奇
    place = {x: i for i, x in enumerate(sorted(P))}
    seen = [False] * len(P)
    swaps = len(P)
    for s in range(len(P)):
        if not seen[s]:
            swaps -= 1
            while not seen[s]:
                seen[s] = True
                s = place[P[s]]
    return swaps % 2


N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
if sorted(A) != sorted(B):
    print("No")
elif len(set(A)) < N:
    print("Yes")
else:
    print("Yes" if parity(A) == parity(B) else "No")
