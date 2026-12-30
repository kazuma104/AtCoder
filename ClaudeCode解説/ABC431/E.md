# ABC431 E - Reflection on Grid

[問題ページ](https://atcoder.jp/contests/abc431/tasks/abc431_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：光の向きも状態にした、重さ 0 と 1 の最短経路**

## 問題の要約

H×W のマス目の各マスは、鏡なし（A）、「＼」の鏡（B）、「／」の鏡（C）のどれかです。左上のマスの左から入れた光を、右下のマスの右へ出すために、変えなければならないマスの最小の個数を求めてください（H×W の合計は 2×10^5 以下）。

## 考え方

光の状態を `(マス, 進む向き)` とします。1つのマスに入ったとき、

- 今の鏡のまま進む：重さ 0
- 鏡を変えて、別の向きに進む：重さ 1

の3通りの進み方があります。最短経路は同じマスを違う向きで2回通る必要がない（近道できる）ので、同じマスを2回変えることは考えなくてよいです。

重さが 0 と 1 だけなので、**0-1 幅優先探索**ができます。「今の回数」の一覧を、増えなくなるまで重さ 0 で広げ、重さ 1 の先は「次の回数」の一覧に入れます。

向きを 右 0、下 1、左 2、上 3 とすると、

- B「＼」：右 ⇔ 下、左 ⇔ 上 なので `d XOR 1`
- C「／」：右 ⇔ 上、左 ⇔ 下 なので `3 − d`

## 小さい例で確認

入力
```text
1
2 3
ABA
ACA
```

出力
```text
1
```

(1, 2) の B で下に曲がります。(2, 2) を B に変えると右に曲がって、右から出ます。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        w = W + 2
        # まわりを壁 "#" で囲む
        S = "#" * w + "".join("#" + row + "#" for row in data[p + 2:p + 2 + H]) + "#" * w
        p += 2 + H
        move = (1, w, -1, -w)
        goal = (H * w + W + 1) * 4  # 右下のマスの右に、右向きで出た状態
        done = [False] * (4 * len(S))
        now = [(w + 1) * 4]
        cost = 0
        while not done[goal]:
            after = []
            while now:
                s = now.pop()
                if done[s]:
                    continue
                done[s] = True
                v, d = s >> 2, s & 3
                c = S[v]
                if c == "#":
                    continue
                a = (v + move[d]) * 4 + d
                b = (v + move[d ^ 1]) * 4 + (d ^ 1)
                e = (v + move[3 - d]) * 4 + 3 - d
                if c == "A":
                    now.append(a)
                    after.append(b)
                    after.append(e)
                elif c == "B":
                    now.append(b)
                    after.append(a)
                    after.append(e)
                else:
                    now.append(e)
                    after.append(a)
                    after.append(b)
            now = after
            cost += 1
        out.append(cost - 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(H W)

## 間違えやすいところ

- 1 行だけのときも、右から出る向きが「右」であることを確かめます。

## 覚えておきたいこと

向きで動きが変わるときは、**(場所, 向き)** を状態にする。重さが 0 と 1 なら 0-1 幅優先探索。
