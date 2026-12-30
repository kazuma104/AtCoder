# ABC147 C - HonestOrUnkind2

[問題ページ](https://atcoder.jp/contests/abc147/tasks/abc147_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索で証言を確かめる**

## 問題の要約

N 人は正直者か不親切な人です。それぞれが「人 x は正直者だ／不親切だ」と証言します。正直者の証言は必ず正しく、不親切な人の証言は分かりません。正直者の最大の人数を求めてください。

- N ≤ 15

## 考え方

誰が正直者かの組み合わせは、`2^15 = 32768` 通りです。全部試します。

それぞれの組み合わせで、**正直者とした人の証言が全部合っているか**を確かめます。合っていれば、人数の最大値を更新します。

不親切な人の証言は、確かめる必要がありません。

## 小さい例で確認

入力
```text
2
1
2 0
1
1 0
```

出力
```text
1
```

お互いに「不親切」と言っているので、正直者は1人までです。

## コード

```python
N = int(input())
statements = []
for _ in range(N):
    A = int(input())
    statements.append([tuple(map(int, input().split())) for _ in range(A)])

best = 0
for state in range(1 << N):
    ok = True
    for i in range(N):
        if state >> i & 1:  # 人 i は正直者
            for x, y in statements[i]:
                if (state >> (x - 1) & 1) != y:
                    ok = False
    if ok:
        best = max(best, bin(state).count("1"))
print(best)
```

計算量：O(2^N × N²)

## 間違えやすいところ

- 不親切な人の証言は、本当のことも嘘もあります。「必ず嘘」ではありません。

## 覚えておきたいこと

人数が少なければ、**全部の組み合わせを仮定して**矛盾を調べる。
