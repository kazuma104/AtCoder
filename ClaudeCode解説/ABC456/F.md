# ABC456 F - Plan Holidays

[問題ページ](https://atcoder.jp/contests/abc456/tasks/abc456_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さ K と K + 1 の窓だけを、区切りで分けて計算**

## 問題の要約

N 日のうち、日 i を休日にするコストは A_i です。両隣が休日の日は、無料で休日にできます。K 日以上続く休日を作る、最小のコストを求めてください（N の合計は 2×10^5 以下）。

## 考え方

### どの日にお金を払うか

続いた休日の区間の中で、「払う日」と「無料の日」を決めます。無料の日の両隣は、先に休日でなければならないので、

- 無料の日は、**隣り合わない**
- 区間の両はしは、払う日

逆に、この条件を満たせば、払う日を全部休日にした後、無料の日を全部うめられます。

### 区間の長さ

長さが K + 2 以上なら、右はしの1日か2日を取り除いて、短くしても、K 以上のままで、コストは増えません（取り除いた後のはしが、払う日になるようにする）。だから、長さは **K か K + 1** だけを調べれば十分です。

### 全部の窓の最小

長さ L の窓を全部調べます。数列を、L 個ずつのかたまりに区切ると、どの窓も、区切りを1つだけまたぎます（または、かたまりとちょうど同じ）。

- 区切りから**左**へのばしたときの最小コスト
- 区切りから**右**へのばしたときの最小コスト

を、「区切りのすぐ隣の日が、払う日か無料の日か」で分けて求めておき、窓ごとに合わせます（両方が無料になる場合だけ、だめ）。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
5 3
3 9 1 5 2
4 4
1 2 3 4
```

出力
```text
3
7
```

1つ目は、日 3 と 5 に払い、4 は無料です。

## コード

```python
import sys


def main():
    INF = 1 << 60
    data = list(map(int, sys.stdin.buffer.read().split()))

    def solve(A, L):  # 長さ L の窓の最小コスト
        N = len(A)
        best = INF
        # 左へのばす：(左はしの日を払う/無料) × (区切りの隣の日を払う/無料) の最小
        paid = [INF] * N  # 区切りの隣が払う日で、左はしが i（払う日）
        free = [INF] * N  # 区切りの隣が無料の日
        for end in range(L - 1, N, L):  # 区切りは end と end + 1 の間
            pp, pf = A[end], INF  # (左はし、隣) = (払う、払う), (払う、無料)
            fp, ff = INF, 0  # (無料、払う), (無料、無料)
            paid[end] = pp
            for i in range(end - 1, end - L, -1):
                a = A[i]
                pp, fp = (pp if pp < fp else fp) + a, pp
                pf, ff = (pf if pf < ff else ff) + a, pf
                paid[i], free[i] = pp, pf
            if pp < best:  # かたまりとちょうど同じ窓
                best = pp
            # 右へのばしながら、窓を合わせる
            pp = pf = fp = ff = INF
            for i in range(end + 1, min(end + L, N)):
                a = A[i]
                if i == end + 1:
                    pp, ff = a, 0
                else:
                    pp, fp = (pp if pp < fp else fp) + a, pp
                    pf, ff = (pf if pf < ff else ff) + a, pf
                l = i - L + 1
                x = paid[l] + (pp if pp < pf else pf)
                if x < best:
                    best = x
                x = free[l] + pp
                if x < best:
                    best = x
        return best

    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        p += 2 + N
        ans = solve(A, K)
        if K < N:
            ans = min(ans, solve(A, K + 1))
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N)

## 間違えやすいところ

- 長さ K だけでは足りません。K = 2 で 1, 9, 1 なら、3 日続けて 2 で済みます。

## 覚えておきたいこと

同じ長さの窓を全部調べるときは、**窓の長さで区切り、左向きと右向きの計算を合わせる**。
