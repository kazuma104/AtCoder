import sys


def main():
    data = sys.stdin.read().split()
    out = []
    for q in range(1, len(data), 2):
        N = int(data[q])
        S = data[q + 1]
        # 場所 1 〜 N-1 が要素。0 と N は、両はしのしるし
        cost = [0] * (N + 1)
        for i in range(1, N):
            a, b = S[i - 1], S[i]
            cost[i] = 1 if a == b else 0 if a == "R" else 2
        left = list(range(-1, N))
        right = list(range(1, N + 2))
        alive = [True] * (N + 1)
        box = [[] for _ in range(N + 1)]
        for i in range(1, N):
            if cost[i] <= N:
                box[cost[i]].append(i)
        total = 0  # g(j)
        j = 0
        ans = [0] * (N + 1)
        x = 0
        while x <= N and total + x <= N:
            if not box[x]:
                x += 1
                continue
            i = box[x].pop()
            if not alive[i] or cost[i] != x:
                continue
            total += x
            j += 1
            if total > N:
                break
            ans[total] = j
            l, r = left[i], right[i]
            if l == 0 or r == N:  # はし：選び直せない
                alive[i] = False
                if l > 0:
                    alive[l] = False
                    l = left[l]
                if r < N:
                    alive[r] = False
                    r = right[r]
                right[l] = r
                left[r] = l
            else:
                alive[l] = alive[r] = False
                c = cost[l] + cost[r] - x
                cost[i] = c
                l, r = left[l], right[r]
                left[i], right[i] = l, r
                right[l] = i
                left[r] = i
                if c <= N:
                    box[c].append(i)
        for k in range(1, N + 1):
            if ans[k] < ans[k - 1]:
                ans[k] = ans[k - 1]
        out.append(" ".join(map(str, ans)))
    print("\n".join(out))


main()
