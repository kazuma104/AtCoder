N = int(input())
s = input()


def solve():
    for first in (0, 1):  # 0 = 羊、1 = 狼
        for second in (0, 1):
            t = [first, second]
            for i in range(1, N + 1):
                me = t[i]
                answer = 0 if s[i % N] == "o" else 1
                # 羊が o、狼が x のときは、両隣が同じ
                different = me ^ answer
                t.append(t[i - 1] ^ different)
            if t[N] == t[0] and t[N + 1] == t[1]:
                return "".join("SW"[x] for x in t[:N])
    return -1


print(solve())
