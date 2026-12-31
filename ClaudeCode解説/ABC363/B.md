# ABC363 B - Japanese Cursed Doll

[問題ページ](https://atcoder.jp/contests/abc363/tasks/abc363_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：P 番目に長い人だけを見る**

## 問題の要約

N 人の髪の長さがあり、全員 1 日に 1 ずつ伸びます。長さ T 以上の人が P 人以上になるのは、何日後か求めてください。

## 考え方

長い順に P 番目の人が T 以上になれば、P 人以上になります。だから、その人だけを見て、`max(0, T − 長さ)` が答えです。

## 小さい例で確認

入力
```text
5 10 3
3 11 1 6 2
```

出力
```text
7
```

長い順で 3 番目は 3 なので、7 日後です。

## コード

```python
N, T, P = map(int, input().split())
L = sorted(map(int, input().split()), reverse=True)
print(max(0, T - L[P - 1]))
```

計算量：O(N log N)

## 間違えやすいところ

- もう条件を満たしているときは 0 です。

## 覚えておきたいこと

「P 人以上が〜」は、**P 番目の人**を見る。
