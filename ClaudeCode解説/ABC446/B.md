# ABC446 B - Greedy Draft

[問題ページ](https://atcoder.jp/contests/abc446/tasks/abc446_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選ばれていない最初のもの**

## 問題の要約

N 人が番号順に、自分の希望リストの中で、まだ選ばれていない一番前のジュースを選びます。なければ水（0）です。それぞれ何を選ぶか求めてください。

- N, M ≤ 100

## 考え方

選ばれたジュースを集合に入れます。1 人ずつ、リストを前から見て、集合にないものを見つけたら選びます。

## 小さい例で確認

入力
```text
3 2
2
1 2
1
1
2
1 2
```

出力
```text
1
0
2
```

2 人目は 1 だけが希望なので、水です。

## コード

```python
N, M = map(int, input().split())
used = {0}
for _ in range(N):
    L = int(input())
    X = list(map(int, input().split()))
    get = 0
    for x in X:
        if x not in used:
            get = x
            used.add(x)
            break
    print(get)
```

計算量：O(NM)

## 間違えやすいところ

- 1 つ選んだら `break` で止めます。

## 覚えておきたいこと

早い者順は、**選ばれたものを集合に入れる**。
