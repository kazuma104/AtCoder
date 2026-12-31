import sys


def main():
    data = sys.stdin.read().split()
    N, K = int(data[0]), int(data[1])
    shortest = {}
    for s in data[2:]:
        n = len(s)
        if n not in shortest or s < shortest[n]:
            shortest[n] = s
    candidates = [shortest[n] for n in sorted(shortest)]
    rev = []  # F を逆の順に並べたもの
    head = ""  # F の最初の 20 文字
    lcp = [0] * 10
    for _ in range(K):
        n = len(rev)
        best = candidates[0]
        for s in candidates[1:]:  # best の方が短い
            d = len(s) - len(best)
            x = (best + head)[:len(s)]
            if len(x) < len(s):  # best + F の方が短く終わる
                if s[:len(x)] < x:
                    best = s
                continue
            if s != x:
                if s < x:
                    best = s
                continue
            # s + F と best + F は、最初の |s| 文字が同じ。F と F[d:] をくらべる
            m = lcp[d]
            if m < n - d and rev[n - 1 - m] < rev[n - 1 - m - d]:
                best = s
        size = len(best)
        text = best + head
        for d in range(1, 10):
            m = 0
            while m < size and m + d < len(text) and text[m] == text[m + d]:
                m += 1
            lcp[d] = m + lcp[d] if m == size else m
        rev.extend(reversed(best))
        head = text[:20]
    print("".join(reversed(rev)))


main()
