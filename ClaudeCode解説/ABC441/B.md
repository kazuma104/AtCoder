# ABC441 B - Two Languages

[問題ページ](https://atcoder.jp/contests/abc441/tasks/abc441_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使える文字だけでできているか**

## 問題の要約

高橋語は文字列 S の文字だけ、青木語は T の文字だけを使います。Q 個の単語（必ずどちらかの単語）について、高橋語だと決まるなら `Takahashi`、青木語だと決まるなら `Aoki`、決まらないなら `Unknown` を出力してください。

## 考え方

単語の文字の集合が、S の集合に含まれるか、T の集合に含まれるかを調べます。

- 両方に含まれる → `Unknown`
- S だけ → `Takahashi`
- T だけ → `Aoki`

集合が含まれるかは `<=` で調べられます。

## 小さい例で確認

入力
```text
3 3
abc
bcd
3
ab
cd
bc
```

出力
```text
Takahashi
Aoki
Unknown
```

a は高橋語だけ、d は青木語だけの文字です。

## コード

```python
N, M = map(int, input().split())
S = set(input())
T = set(input())
for _ in range(int(input())):
    w = set(input())
    if w <= S and w <= T:
        print("Unknown")
    elif w <= S:
        print("Takahashi")
    else:
        print("Aoki")
```

計算量：O(単語の長さの合計)

## 間違えやすいところ

- 両方の場合を先に調べます。

## 覚えておきたいこと

集合が含まれるかは `A <= B`。
