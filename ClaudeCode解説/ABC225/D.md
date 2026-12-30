# ABC225 D - Play Train

[問題ページ](https://atcoder.jp/contests/abc225/tasks/abc225_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前と後ろを覚える**

## 問題の要約

N 個の電車を、連結したり分離したりします。電車 x を含むつながりを、先頭から順に答えてください。

- N, Q ≤ 10^5、出力する個数の合計 ≤ 10^6

## 考え方

それぞれの電車について、「すぐ前の電車」と「すぐ後ろの電車」を覚えておきます（いなければ 0）。

- 連結：x の後ろを y、y の前を x にする
- 分離：両方を 0 に戻す
- 質問：x から前へたどって先頭を見つけ、そこから後ろへ順に出力する

出力の合計が100万個以下なので、そのままたどっても間に合います。

## 小さい例で確認

入力
```text
3 3
1 2 1
1 1 3
3 1
```

出力
```text
3 2 1 3
```

2 - 1 - 3 とつながっています。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
front = [0] * (N + 1)
back = [0] * (N + 1)
for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x, y = query[1:]
        back[x] = y
        front[y] = x
    elif query[0] == 2:
        x, y = query[1:]
        back[x] = 0
        front[y] = 0
    else:
        x = query[1]
        while front[x]:  # 先頭まで戻る
            x = front[x]
        train = []
        while x:
            train.append(x)
            x = back[x]
        print(len(train), *train)
```

計算量：O(Q + 出力の合計)

## 間違えやすいところ

- 最初に、つながっている電車の数を出力します。

## 覚えておきたいこと

つなげる・切るだけなら、**前と後ろの番号を持つ**（連結リスト）。
