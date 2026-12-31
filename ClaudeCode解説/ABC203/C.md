# ABC203 C - Friends and Travel costs

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：会う順に進む**

## 問題の要約

K 円持って村 0 から出発し、1つ進むのに1円かかります。村 A_i に着くと、B_i 円もらえます。どこまで行けますか。

- N ≤ 2×10^5

## 考え方

「もらったお金の合計」が、そのまま**行ける一番遠い村**になります（最初は K）。

友達を村の順に並べ、近い順に見ます。

- その村が、今行ける範囲（K 以下）にある → B 円もらって、行ける範囲が広がる
- 範囲にない → そこには着けないので終わり

## 小さい例で確認

入力
```text
2 3
2 1
5 10
```

出力
```text
4
```

3円で村2に着き、1円もらって村4まで。村5には届きません。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
friends = sorted(tuple(map(int, input().split())) for _ in range(N))
for a, b in friends:
    if a > K:
        break
    K += b
print(K)
```

計算量：O(N log N)

## 間違えやすいところ

- 友達は村の順に並んでいないので、並べ替えが必要です。

## 覚えておきたいこと

使ったお金を引くより、**行ける一番遠い場所**を持つと簡単。
