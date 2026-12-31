# ABC160 E - Red and Green Apples

[問題ページ](https://atcoder.jp/contests/abc160/tasks/abc160_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な分だけ候補にする**

## 問題の要約

赤のリンゴを X 個、緑を Y 個食べます。無色のリンゴは、どちらの色にもできます。美味しさの合計の最大値を求めてください。

- 個数は 10^5 以下

## 考え方

赤いリンゴは X 個より多く食べないので、**美味しい方から X 個**だけを候補にします。緑も同じように Y 個だけを候補にします。

これらに無色のリンゴを全部加えて、美味しい方から `X + Y` 個を選びます。

選ばれた赤は X 個以下、緑は Y 個以下なので、足りない分は無色に色を塗ってちょうど合わせられます。

## 小さい例で確認

入力
```text
1 2 2 2 1
2 4
5 1
3
```

出力
```text
12
```

赤 4、緑 5,1、無色 3 から3個選んで 12 です。

## コード

```python
X, Y, A, B, C = map(int, input().split())
p = sorted(map(int, input().split()), reverse=True)
q = sorted(map(int, input().split()), reverse=True)
r = list(map(int, input().split()))
apples = sorted(p[:X] + q[:Y] + r, reverse=True)
print(sum(apples[:X + Y]))
```

計算量：O(N log N)（N はリンゴの合計）

## 間違えやすいところ

- 最初に全部混ぜて選ぶと、赤が X 個より多くなることがあります。

## 覚えておきたいこと

上限のあるものは、**上限の数だけ先に候補をしぼる**。
