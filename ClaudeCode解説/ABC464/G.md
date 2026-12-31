# ABC464 G - Celester 2

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣り合わない場所を選ぶ。選び直しを「差」で持つ**

## 問題の要約

N 日間の天気（S か R）を、k 回まで変えられます。「雨の次の日が晴れ」の場所の個数の最大を、k = 0〜N の全部について求めてください（N の合計は 10^6 以下）。

## 考え方

### 選ぶ問題に直す

「雨、晴れ」の2日の組を j 個、重ならないように決めて、その形に変えるとします。日 i と i + 1 を組にするコスト c_i は、もとの天気が、

- RS なら 0、SR なら 2、同じ天気（SS か RR）なら 1

組が重ならないとは、「c の列で、**隣り合わない** j 個を選ぶ」ことです。コストの合計の最小を g(j) とすれば、k 回での答えは、`g(j) ≤ k` となる最大の j です。

### 1個ずつ増やす

隣り合わないものを選ぶ問題は、次の有名な方法で、j を 1 ずつ増やせます。

1. 今の列で、一番小さい c を選び、答えに足す
2. 選んだものと両隣を、1つの新しい要素にまとめる。値は `（左隣） + （右隣） − （選んだもの）`

まとめた要素を後で選ぶことは、「前に選んだものをやめて、両隣を選び直す」ことを表します。合計の個数は、ちょうど 1 増えます。はしの要素で、隣が片方しかないときは、選び直せないので、その2つを列から消します。

### 小さい順に取り出す

選ぶ値は、だんだん大きくなる（小さくはならない）ことが分かっています。値は小さい整数なので、優先度付きキューの代わりに、**値ごとの箱**に番号を入れておき、小さい箱から順に調べます。これで O(N) です。合計が N をこえたら、もう必要ないので終わります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
4
SSRR
3
RRS
```

出力
```text
0 1 2 2 2
1 1 1 1
```

1つ目で 2 個にするには、RSRS にするので、2 回変えます。

## コード

```python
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
```

計算量：O(N)

## 間違えやすいところ

- 安い所から取るだけ（選び直しなし）では、後で最善でなくなります。

## 覚えておきたいこと

「隣り合わない j 個を最小コストで」は、**選んだものを `左 + 右 − 自分` に置きかえる**と、選び直しができる。
