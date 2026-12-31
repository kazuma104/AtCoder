# ABC485 B - Faucets and Drains

[問題ページ](https://atcoder.jp/contests/abc485/tasks/abc485_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部 x の行か列を探す**

## 問題の要約

N 個の蛇口と M 個の排水管のうち、ちょうど 1 つが詰まっています。蛇口 i と排水管 j の両方が詰まっていないとき S_i の j 文字目は `o`、違えば `x` です。詰まっているのはどれか、`Faucet i` か `Drain j` の形で答えてください。

## 考え方

蛇口 i が詰まっていれば i 行目が全部 `x`、排水管 j が詰まっていれば j 列目が全部 `x` になります。全部 `x` の行か列を探します。N と M は 2 以上なので、両方が見つかることはありません。

## 小さい例で確認

入力
```text
2 3
oxo
oxo
```

出力
```text
Drain 2
```

2 列目が全部 x です。

## コード

```python
N, M = map(int, input().split())
S = [input() for _ in range(N)]
for i in range(N):
    if "o" not in S[i]:
        print("Faucet", i + 1)
for j, c in enumerate(zip(*S), 1):
    if "o" not in c:
        print("Drain", j)
```

計算量：O(NM)

## 間違えやすいところ

- `x` が 1 つあるだけでは、行と列のどちらが原因か分かりません。

## 覚えておきたいこと

原因は、**行全体・列全体**で判断する。
