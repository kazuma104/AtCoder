# ABC122 D - We Like AGC

[問題ページ](https://atcoder.jp/contests/abc122/tasks/abc122_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の3文字を覚えるDP**

## 問題の要約

A, C, G, T の長さ N の文字列で、`AGC` を含まず、隣り合う2文字を1回入れ替えても `AGC` が現れないものは何個ありますか。10^9+7 で割った余りを求めてください。

- N ≤ 100

## 考え方

### 禁止される形

1回の入れ替えで `AGC` になるものを逆に考えると、次の形が禁止です。

- `AGC`（そのまま）
- `GAC`、`ACG`（中の2文字を入れ替えると AGC）
- `A?GC`、`AG?C`（`?` は何でも。隣と入れ替えると AGC）

### DP

1文字ずつ後ろに足していきます。禁止かどうかは**最後の4文字**で決まるので、「最後の3文字」を状態として覚えます。状態は最大 4³ = 64 個です。

新しい文字を足した4文字が、禁止の形を含んでいなければ次へ進めます。

最初は、関係のない文字 `T` が3つあるとして始めます。T は禁止の形の決まった位置に出てこないので、影響しません。

## 小さい例で確認

入力
```text
3
```

出力
```text
61
```

4³ = 64 個のうち、AGC、GAC、ACG の3個が禁止です。

## コード

```python
from collections import defaultdict

N = int(input())
MOD = 10**9 + 7


def ok(s):
    # s は4文字。禁止の形がなければ True
    if "AGC" in s or "GAC" in s or "ACG" in s:
        return False
    if s[0] == "A" and s[3] == "C" and "G" in (s[1], s[2]):  # AG?C と A?GC
        return False
    return True


dp = {"TTT": 1}  # dp[最後の3文字] = 個数
for _ in range(N):
    new = defaultdict(int)
    for last, count in dp.items():
        for c in "ACGT":
            if ok(last + c):
                new[last[1:] + c] += count
    dp = {key: value % MOD for key, value in new.items()}
print(sum(dp.values()) % MOD)
```

計算量：O(N × 64 × 4)

## 間違えやすいところ

- 離れた2文字の間に別の文字がある形（`A?GC`、`AG?C`）を忘れやすいです。

## 覚えておきたいこと

文字列を数える DP では、**判定に必要な最後の何文字か**だけを覚える。
