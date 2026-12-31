# ABC371 B - Taro

[問題ページ](https://atcoder.jp/contests/abc371/tasks/abc371_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：その家で初めての男の子**

## 問題の要約

N 軒の家に M 人の赤ちゃんが順に生まれます。その家で最初に生まれた男の子（`M`）だけが「太郎」です。それぞれの赤ちゃんが太郎なら `Yes`、違えば `No` を出力してください。

## 考え方

家ごとに、もう太郎がいるかの印を持ちます。男の子で、まだいなければ太郎で、印をつけます。

## 小さい例で確認

入力
```text
2 4
1 M
1 M
2 F
2 M
```

出力
```text
Yes
No
No
Yes
```

女の子は数えません。

## コード

```python
N, M = map(int, input().split())
taro = set()
for _ in range(M):
    a, b = input().split()
    if b == "M" and a not in taro:
        taro.add(a)
        print("Yes")
    else:
        print("No")
```

計算量：O(M)

## 間違えやすいところ

- 女の子が先に生まれても、印をつけません。

## 覚えておきたいこと

「初めて」は、**もう見たものの集合**で調べる。
