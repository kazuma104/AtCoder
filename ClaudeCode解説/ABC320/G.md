# ABC320 G - Slot Strategy 2 (Hard)

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：早い時刻から順に、マッチングを広げる**

## 問題の要約

長さ M の数字の列が書かれた N 個のリールを、1秒に1つずつ止めて、全部同じ数字にします。最小の秒数を求めてください（無理なら −1）。

- N ≤ 100、M ≤ 10^5

## 考え方

そろえる数字を決めて（10通り）、それぞれ最小の時刻を求めます。

### マッチング

「リール」と「時刻」を結ぶグラフを考えます。リール i が時刻 t にその数字になるなら、辺があります。全部のリールに違う時刻を割り当てられればよいので、**二部グラフのマッチング**です。

ほかのリールが使う時刻は N − 1 個以下なので、リールごとに、その数字になる時刻を**早い順に N 個**だけ考えれば十分です。辺は `N²` = 1万本以下になります。

### 時刻の早い順に加える

時刻を早い順に1つずつ加え、その時刻から始まる「増加道」（リールの割り当てを順に入れかえて、1つ多く割り当てる道）を探します。割り当てが N 個になったときの時刻が、その数字での最小です。

### 速くする工夫

増加道が見つからなかったとき、調べたリールは、次に増加道が見つかるまで調べ直す必要がありません。だから、「調べた」印を消すのは、見つかったときだけにします。

## 小さい例で確認

入力
```text
3 10
1937458062
8124690357
2385760149
```

出力
```text
6
```

C 問題と同じ例です。

## コード

```python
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
```

計算量：O(10 × N³)

## 間違えやすいところ

- リールごとに時刻を N 個用意しないと、ほかのリールとぶつかったときに足りなくなります。

## 覚えておきたいこと

「全員に違う時刻を割り当てる最小の時刻」は、**早い時刻から順に増加道を探す**。
