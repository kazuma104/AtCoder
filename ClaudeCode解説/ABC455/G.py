import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    P1, P2 = 2147483647, 2147483629
    p = 1
    out = []
    noise = [random.getrandbits(61) for _ in range(200005)]
    h1 = [random.randrange(P1) for _ in range(200005)]
    h2 = [random.randrange(P2) for _ in range(200005)]

    def each(N, A, first, B):  # どの整数も B 回ずつ
        H = [0] * (N + 1)
        times = [0] * (N + 1)
        inside = [0] * (N + 1)  # 窓の中の回数
        count = {0: 1}
        left = 0
        x = 0
        ans = 0
        for r in range(N):
            v = A[r]
            t = times[v]
            if t > 0:
                x ^= noise[first[v] + t]
            t += 1
            if t == B:
                t = 0
            else:
                x ^= noise[first[v] + t]
            times[v] = t
            H[r + 1] = x
            inside[v] += 1
            while inside[v] > B:
                count[H[left]] -= 1
                inside[A[left]] -= 1
                left += 1
            c = count.get(x, 0)
            ans += c
            count[x] = c + 1
        return ans

    def kinds(N, A, B):  # ちょうど B 種類
        G1, G2 = [0] * (N + 1), [0] * (N + 1)
        for i in range(N):
            G1[i + 1] = (G1[i] + h1[A[i]]) % 2147483647
            G2[i + 1] = (G2[i] + h2[A[i]]) % 2147483629
        # start[r] = 右はしが r のときの、B 種類以下になる一番左の左はし
        inside = [0] * (N + 1)
        d = s1 = s2 = x = 0
        ans = 0
        r = 0
        while r < N:
            # 左はし x の集まりが続く、右はしの範囲を求める
            v = A[r]
            if inside[v] == 0:
                d += 1
                s1 += h1[v]
                s2 += h2[v]
            inside[v] += 1
            r += 1
            while d > B:
                u = A[x]
                inside[u] -= 1
                if inside[u] == 0:
                    d -= 1
                    s1 -= h1[u]
                    s2 -= h2[u]
                x += 1
            if d < B:
                continue
            begin = r
            while r < N and inside[A[r]] > 0:
                inside[A[r]] += 1
                r += 1
            # 右はしは begin 〜 r、左はしは x から、次の集まりの x の手前まで
            y = x
            if r < N:
                # 次の整数を入れるために、どれか 1 種類がなくなる所まで進める
                while True:
                    u = A[y]
                    inside[u] -= 1
                    y += 1
                    if inside[u] == 0:
                        break
                for i in range(x, y):
                    inside[A[i]] += 1
            else:
                y = N
            m1, m2 = s1 % P1, s2 % P2
            count = {}
            l = x
            for q in range(begin, r + 1):
                while l < y and l < q:
                    k = (B * G1[l] - l * m1) % 2147483647 << 31 | (B * G2[l] - l * m2) % 2147483629
                    count[k] = count.get(k, 0) + 1
                    l += 1
                k = (B * G1[q] - q * m1) % 2147483647 << 31 | (B * G2[q] - q * m2) % 2147483629
                ans += count.get(k, 0)
        return ans

    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        first = [0] * (N + 2)  # 整数ごとの、乱数の置き場所
        for v in A:
            first[v + 1] += 1
        for v in range(1, N + 2):
            first[v] += first[v - 1]
        for B in data[p + 2 + N:p + 2 + N + K]:
            out.append(f"{each(N, A, first, B)} {kinds(N, A, B)}")
        p += 2 + N + K
    print("\n".join(out))


main()
