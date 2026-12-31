import sys
sys.setrecursionlimit(10000)


def main():
    N, M = map(int, input().split())
    S = [input().strip() for _ in range(N)]
    best = 10**18
    for digit in "0123456789":
        reels = {}  # 時刻 → その時刻に数字が出るリール
        for i, s in enumerate(S):
            places = []
            p = s.find(digit)
            while p >= 0 and len(places) < N:
                places.append(p)
                p = s.find(digit, p + 1)
            if not places:
                break
            k = 0
            while len(places) < N:
                places.append(places[k] + M)
                k += 1
            for t in places:
                reels.setdefault(t, []).append(i)
        else:
            owner = [-1] * N  # リールに割り当てた時刻
            seen = [False] * N

            def search(t):
                for i in reels[t]:
                    if not seen[i]:
                        seen[i] = True
                        if owner[i] < 0 or search(owner[i]):
                            owner[i] = t
                            return True
                return False

            count = 0
            for t in sorted(reels):
                if t >= best:
                    break
                if search(t):
                    seen = [False] * N
                    count += 1
                    if count == N:
                        best = t
                        break
    print(best if best < 10**18 else -1)


main()
