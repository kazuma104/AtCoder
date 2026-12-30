# ABC317 G - Rearranging

[問題ページ](https://atcoder.jp/contests/abc317/tasks/abc317_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：完全マッチングを M 回取り出す**

## 問題の要約

N×M のマスに、1〜N がちょうど M 個ずつ書かれています。行ごとに中の数を並べ替えて、どの列にも 1〜N が1つずつあるようにしてください（無理なら No）。

- N, M ≤ 100

## 考え方

1つの列を作るには、行ごとに数を1つずつ選び、選んだ数が全部違うようにします。これは、「行」と「数」を結ぶ**二部グラフの完全マッチング**です。

### 必ずできる

どの行にも M 個の数があり、どの数も M 個あります。つまり、行からも数からも、辺がちょうど M 本ずつ出ています。このようなグラフには、必ず完全マッチングがあることが知られています（**ホールの結婚定理**）。

1つの列を取り出すと、行からも数からも辺が M − 1 本ずつになり、また同じ条件を満たします。だから、M 回繰り返せば全部の列が作れます。答えはいつも Yes です。

### マッチングの求め方

行を1つずつ加え、使いたい数がもう使われていれば、使っている行に別の数へ移ってもらう、という**増加道**の方法を使います。

## 小さい例で確認

入力
```text
3 2
1 1
2 3
2 3
```

出力
```text
Yes
1 1
3 2
2 3
```

2・3行目で、2 と 3 を違う列に置きます。

## コード

```python
def main():
    N, M = map(int, input().split())
    count = [[0] * N for _ in range(N)]  # 行 i に残っている数 x の個数
    for i in range(N):
        for x in map(int, input().split()):
            count[i][x - 1] += 1
    B = [[] for _ in range(N)]
    for _ in range(M):
        owner = [-1] * N  # 数 x を使っている行

        def search(i, seen):
            for x in range(N):
                if count[i][x] and not seen[x]:
                    seen[x] = True
                    if owner[x] < 0 or search(owner[x], seen):
                        owner[x] = i
                        return True
            return False

        for i in range(N):
            search(i, [False] * N)
        for x in range(N):
            B[owner[x]].append(x + 1)
            count[owner[x]][x] -= 1
    print("Yes")
    for row in B:
        print(*row)


main()
```

計算量：O(M × N³)（実際はずっと速い）

## 間違えやすいところ

- 1つの行に同じ数がいくつもあることがあります。個数で持ちます。

## 覚えておきたいこと

どの頂点の辺の数も同じ二部グラフは、**完全マッチングに分けられる**。
