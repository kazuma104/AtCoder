import sys


def first(P, K, l, r):  # l <= P x mod K <= r となる最小の x（なければ -1）
    if l == 0:
        return 0
    P %= K
    if P == 0:
        return -1
    x = (l + P - 1) // P
    if P * x <= r:
        return x
    # P x - K y が l 以上 r 以下。つまり K y mod P が (-r) mod P 以上 (-l) mod P 以下
    y = first(K % P, P, -r % P, -l % P)
    if y < 0:
        return -1
    return (l + K * y + P - 1) // P


def solve(K, S):
    L = len(S)
    s = 0
    for i in range(0, L, 9):
        part = S[i:i + 9]
        s = (s * 10 ** len(part) + int(part)) % K
    power = pow(10, L, K)
    for total in range(10):  # 付け足す桁数
        best = None
        for i in range(total + 1):
            j = total - i
            ten = 10**j
            P = power * ten % K
            Q = s * ten % K
            low = 0
            if i > 0:
                low = 10 ** (i - 1)
            # b = -(P (low + x) + Q) mod K が ten 未満
            now = (P * low + Q) % K
            if i == 0:
                a = 0
                if -now % K >= ten:
                    continue
            else:
                w = min(ten, K) - 1
                # -now - P x の余りが 0 以上 w 以下、つまり P x mod K が -now-w 〜 -now
                l, r = (-now - w) % K, -now % K
                x = 0 if l > r else first(P, K, l, r)
                if x < 0 or low + x >= 10**i:
                    continue
                a = low + x
            b = -(P * a + Q) % K
            text = (str(a) if i else "") + S + (str(b).zfill(j) if j else "")
            if best is None or text < best:
                best = text
        if best is not None:
            return best


data = sys.stdin.read().split()
for t in range(int(data[0])):
    print(solve(int(data[1 + 2 * t]), data[2 + 2 * t]))
