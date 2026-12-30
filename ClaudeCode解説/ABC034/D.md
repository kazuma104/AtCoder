# ABC034 D - 食塩水

[問題ページ](https://atcoder.jp/contests/abc034/tasks/abc034_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平均の最大化（二分探索）**

## 問題の要約

濃さ p% の食塩水が w グラムずつ、N 個の容器にあります。K 個を選んで混ぜるとき、濃さの最大値を求めてください。

- N ≤ 1000

## 考え方

### 濃い順に選ぶのは間違い

重さが違うので、濃い順に K 個選んでも最大になるとは限りません。

### 答えを決め打つ

「濃さを X% 以上にできるか？」を考えます。選んだ容器について、条件は次のように書けます。

```
Σ(w × p) ÷ Σ w ≥ X   ⇔   Σ w × (p − X) ≥ 0
```

右の形なら、容器ごとに `w × (p − X)` を計算して、**大きい順に K 個**選べば最大になります。その合計が 0 以上なら可能です。

X は大きいほど難しくなるので、二分探索で最大の X を探します。

## 小さい例で確認

入力
```text
3 2
100 10
200 15
50 20
```

出力
```text
16.0
```

2番目と3番目を選ぶと、塩は 30 + 10 = 40g、全体は 250g なので 16% です。1番目と3番目なら 20 ÷ 150 で約13.3%です。

## コード

```python
N, K = map(int, input().split())
bottles = [tuple(map(int, input().split())) for _ in range(N)]


def possible(X):
    scores = sorted((w * (p - X) for w, p in bottles), reverse=True)
    return sum(scores[:K]) >= 0


low, high = 0, 100
for _ in range(60):
    mid = (low + high) / 2
    if possible(mid):
        low = mid
    else:
        high = mid
print(round(low, 9))
```

計算量：O(N log N × 繰り返しの回数)

## 間違えやすいところ

- 平均の平均を取ってはいけません。塩の合計を、全体の重さの合計で割ります。

## 覚えておきたいこと

**割り算の形の最大化**は、「X 以上にできるか」に直して二分探索。
