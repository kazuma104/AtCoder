# ABC386 F - Operate K

[問題ページ](https://atcoder.jp/contests/abc386/tasks/abc386_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：操作の回数ごとに、一番遠くまで進む**

## 問題の要約

文字列 S に、「1文字入れる・消す・変える」を K 回以下行って T にできますか。

- |S|, |T| ≤ 5×10^5、K ≤ 20

## 考え方

普通の編集距離の DP は `|S| × |T|` の表なので、とても間に合いません。K が 20 以下と小さいことを使います。

`far[d]` = 今の操作の回数で、「T の位置 − S の位置 = d」のずれのときに、S の先頭から一番遠くまで合わせられる長さ

ずれ d は −K〜K だけです。操作を1回増やすと、

- 変える：ずれは同じで、1 進む
- 消す：S だけ1進む。ずれは d + 1 から d へ
- 入れる：T だけ1進む。ずれは d − 1 から d へ

進んだ後は、文字が同じ間、**ただで進めるだけ進みます**。

ただで進む部分は、1文字ずつではなく、1000 文字くらいをまとめてくらべると、とても速くなります。

S の最後まで行き、ずれが `|T| − |S|` なら、`Yes` です。

## 小さい例で確認

入力
```text
3
abc
awtf
```

出力
```text
Yes
```

b→w、c→t、f を入れる、の3回です。

## コード

```python
def main():
    K = int(input())
    S = input()
    T = input()
    n, m = len(S), len(T)
    STEP = 1000

    def run(i, j):  # S の i、T の j から、同じ間進んだ後の i
        while i < n and j < m and S[i:i + STEP] == T[j:j + STEP]:
            i += STEP
            j += STEP
        while i < n and j < m and S[i] == T[j]:
            i += 1
            j += 1
        return min(i, n)

    far = {0: run(0, 0)}
    for _ in range(K):
        new = {}
        for d, i in far.items():
            for e, k in ((d, i + 1), (d - 1, i + 1), (d + 1, i)):
                k = min(k, n, m - e)
                if k >= 0 and k > new.get(e, -1):
                    new[e] = k
        far = {d: run(i, i + d) for d, i in new.items()}
    print("Yes" if far.get(m - n) == n else "No")


main()
```

計算量：O(K² + K × |S|)（ほとんどはまとめてくらべるので、とても速い）

## 間違えやすいところ

- 長さの差が K より大きいと、必ず `No` です。

## 覚えておきたいこと

違いが少ないときの編集距離は、**「操作の回数」と「ずれ」を状態にして、一番遠くまで進む**。
