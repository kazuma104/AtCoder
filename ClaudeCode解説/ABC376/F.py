import sys
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    fixed = 0  # 前の指示で動かした手の場所
    who = "L"
    INF = 1 << 60
    state = {1: 0}  # もう一方の手の場所 -> 最小の回数
    for _ in range(Q):
        h, t = input().split()
        t = int(t) - 1
        new = {}
        for place, cost in state.items():
            if h == who:
                cur, other = fixed, place
            else:
                cur, other = place, fixed
            for sign in (1, -1):  # 右回りと左回り
                d = (t - cur) * sign % N
                e = (other - cur) * sign % N
                if e > d:
                    after, c = other, cost + d
                else:
                    after, c = (t + sign) % N, cost + 2 * d + 1 - e
                if c < new.get(after, INF):
                    new[after] = c
        state = new
        who, fixed = h, t
    print(min(state.values()))


main()
