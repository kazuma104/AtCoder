# ABC310 D - Peaceful Teams

[問題ページ](https://atcoder.jp/contests/abc310/tasks/abc310_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1人ずつ、入るチームを決める**

## 問題の要約

N 人を T チームに分けます。M 組の相性の悪い人たちは、同じチームにできません。どのチームにも1人以上入れるとき、分け方は何通りですか（チームに区別はない）。

- N ≤ 10

## 考え方

人を順に、「今あるチームのどれか」か「**新しいチーム**」に入れていきます。新しいチームは、いつも1つだけと考えるので、チームの順番だけが違うものを2回数えることはありません。

N = 10 の分け方は、全部で約11.6万通りなので、全部試せます。

入れるとき、そのチームに相性の悪い人がいないかを調べます。最後にチームの数がちょうど T なら、1通りと数えます。

## 小さい例で確認

入力
```text
5 2 2
1 3
3 4
```

出力
```text
4
```

3 と {1, 4} は別のチームで、2 と 5 はどちらでもよいので4通りです。

## コード

```python
N, T, M = map(int, input().split())
bad = [set() for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    bad[b - 1].add(a - 1)
teams = []


def search(i):
    if i == N:
        return 1 if len(teams) == T else 0
    count = 0
    for team in teams:
        if not bad[i] & team:
            team.add(i)
            count += search(i + 1)
            team.discard(i)
    if len(teams) < T:
        teams.append({i})
        count += search(i + 1)
        teams.pop()
    return count


print(search(0))
```

計算量：O(分け方の数 × N)

## 間違えやすいところ

- 「T チームのどれに入れるか」を全部試すと、チームの名前だけが違うものを `T!` 倍数えてしまいます。

## 覚えておきたいこと

区別のないグループ分けは、**「今あるグループ」か「新しいグループ1つ」**に入れる。
