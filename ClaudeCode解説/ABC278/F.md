# ABC278 F - Shiritori

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使った単語の集合で勝ち負けを決める**

## 問題の要約

N 個の単語で、2人がしりとりをします。同じ単語は2回使えません。先に言えなくなった方の負けです。2人が最善をつくすとき、どちらが勝つか答えてください。

- N ≤ 16

## 考え方

ゲームの状態は、「使った単語の集合」と「最後の文字」だけで決まります。集合は `2^16` 通り、最後の文字は26通りです。

`win(集合, 最後の文字)` = 今から言う人が勝てるか、とします。

- 言える単語の中に、「言った後、相手が負ける」ものが1つでもあれば、勝ち
- なければ（言える単語がないときも）、負け

これを**メモ化再帰**で計算します。

## 小さい例で確認

入力
```text
3
ab
bc
ca
```

出力
```text
First
```

ab → bc → ca で、後の人が言えなくなります。

## コード

```python
from functools import lru_cache

N = int(input())
S = [input() for _ in range(N)]


@lru_cache(maxsize=None)
def win(used, last):
    for i in range(N):
        if used >> i & 1 == 0 and (last == "" or S[i][0] == last):
            if not win(used | 1 << i, S[i][-1]):
                return True
    return False


print("First" if win(0, "") else "Second")
```

計算量：O(2^N × N × 26)

## 間違えやすいところ

- 最初の単語は何でもよいです。最後の文字を空にして区別します。

## 覚えておきたいこと

2人のゲームは、「**相手を負けの状態にできるなら勝ち**」を、後ろから決める。
