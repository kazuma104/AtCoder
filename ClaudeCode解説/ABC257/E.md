# ABC257 E - Addition and Multiplication 2

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁数を最大にしてから、上の桁を大きく**

## 問題の要約

x = 0 から始めて、C_i 円で数字 i を後ろに付けられます。予算 N 円で作れる最大の x を求めてください。

- N ≤ 10^6

## 考え方

数の大小は、まず**桁数**で決まります。だから、一番安い数字だけを使ったときの桁数 `K = N ÷ min(C)` が、最大の桁数です。

次に、**上の桁から順に**、できるだけ大きい数字を選びます。数字 d を選んでよいのは、「d の値段を払った後でも、残りの桁を一番安い数字で埋められる」ときです。

```
残りのお金 − C_d ≥ (残りの桁数) × min(C)
```

9 から順に調べて、初めて条件を満たした数字を選びます。

## 小さい例で確認

入力
```text
5
5 4 3 3 2 5 3 5 3
```

出力
```text
95
```

最大2桁です。9（3円）の後に 5（2円）を付けられます。

## コード

```python
def main():
    N = int(input())
    C = [0] + list(map(int, input().split()))
    cheapest = min(C[1:])
    K = N // cheapest
    if K == 0:
        print(0)
        return
    answer = []
    d = 9
    for rest in range(K - 1, -1, -1):  # この後の桁数
        # 残りのお金は減る一方なので、大きい数字に戻る必要はない
        while N - C[d] < rest * cheapest:
            d -= 1
        N -= C[d]
        answer.append(str(d))
    print("".join(answer))


main()
```

計算量：O(N)

## 間違えやすいところ

- 1桁も作れないときは 0 を出力します。

## 覚えておきたいこと

一番大きい数を作るには、**桁数を最大にしてから、上の桁から貪欲に**。
