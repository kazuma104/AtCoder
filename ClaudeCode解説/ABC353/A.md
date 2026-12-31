# ABC353 A - Buildings

[問題ページ](https://atcoder.jp/contests/abc353/tasks/abc353_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初に高いビル**

## 問題の要約

N 個のビルの高さがあります。1 番目より高いビルのうち、一番左のものは何番目か求めてください（なければ −1）。

## 考え方

左から順に調べ、見つけたら止めます。

## 小さい例で確認

入力
```text
4
3 2 5 2
```

出力
```text
3
```

5 が初めて 3 をこえます。

## コード

```python
N = int(input())
H = list(map(int, input().split()))
ans = -1
for i in range(N):
    if H[i] > H[0]:
        ans = i + 1
        break
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 一番高いビルではなく、一番左のビルです。

## 覚えておきたいこと

最初の 1 つは `break`。
