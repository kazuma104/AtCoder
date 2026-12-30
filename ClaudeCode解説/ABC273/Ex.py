import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    ans = 0

    def reset():
        # following[i] = {k: まっすぐな部分 i の k 個目で曲がった先の番号}
        return [{}, {}], [[(0, 0)], [(0, 0)]]

    following, stacks = reset()
    start = 0  # 作れない組が最後に出た番号
    root = 0  # 根を最後に通ったのは何番目か
    total = 0  # Σ (最後に通った番号 - start)
    for r in range(1, N + 1):
        a, b = data[2 * r - 1], data[2 * r]
        if gcd(a, b) != 1:
            following, stacks = reset()
            start = r
            root = 0
            total = 0
            continue
        if a > 0 and b > 0:
            time = r - start
            total += time - root
            root = time
            line = 0 if a > b else 1  # 最初に進む向き
            while a != b:  # (1, 1) になるまで
                if a > b:
                    k = (a - 1) // b
                    a -= k * b
                else:
                    k = (b - 1) // a
                    b -= k * a
                # まっすぐな部分 line の先頭から k 個を、time で塗る
                # スタックには (先頭から何個目まで, 時刻)。上ほど先頭に近い
                stack = stacks[line]
                done = 0
                while len(stack) > 1 and stack[-1][0] <= k:
                    end, old = stack.pop()
                    total += (time - old) * (end - done)
                    done = end
                if done < k:  # 途中まで重なる部分
                    old = stack[-1][1]
                    total += (time - old) * (k - done)
                stack.append((k, time))
                if a != b:
                    branch = following[line]
                    if k not in branch:
                        branch[k] = len(stacks)
                        following.append({})
                        stacks.append([(0, 0)])
                    line = branch[k]
        ans += total
    print(ans % MOD)


main()
