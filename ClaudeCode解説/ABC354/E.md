# ABC354 E - Remove Pairs

[問題ページ](https://atcoder.jp/contests/abc354/tasks/abc354_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残っているカードの集合で、勝ち負けを決める**

## 問題の要約

N 枚のカードの表と裏に数があります。交互に、「表同士が同じ」か「裏同士が同じ」2枚を取り除き、できなくなった方が負けです。どちらが勝ちますか。

- N ≤ 18

## 考え方

状態は、「残っているカードの集合」だけです。`2^18` = 約26万通りなので、全部調べられます。

`win[S]` = 集合 S が残っているとき、今の番の人が勝てるか、とします。

取り除ける組 (i, j) が S に含まれていて、取り除いた後の集合で相手が負けるなら、勝てます。1つもなければ負けです。

S の小さい順に計算すれば、取り除いた後の集合の結果は、もう分かっています。

組は多くても 153 個なので、全部で約4000万回です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 9
2 5
4 9
1 4
2 5
```

出力
```text
Aoki
```

公式の例と同じです。

## コード

```python
def main():
    N = int(input())
    cards = [tuple(map(int, input().split())) for _ in range(N)]
    pairs = []
    for i in range(N):
        for j in range(i):
            if cards[i][0] == cards[j][0] or cards[i][1] == cards[j][1]:
                pairs.append(1 << i | 1 << j)
    win = bytearray(1 << N)
    for S in range(1 << N):
        for p in pairs:
            if S & p == p and not win[S ^ p]:
                win[S] = 1
                break
    print("Takahashi" if win[-1] else "Aoki")


main()
```

計算量：O(2^N × N²)

## 間違えやすいところ

- 取り除いたカードはもどりません。残りの集合は、必ず小さくなります。

## 覚えておきたいこと

状態が少ないゲームは、**「相手が負ける状態にできるか」**を、小さい状態から順に調べる。
