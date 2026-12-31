# ABC454 D - (xx)

[問題ページ](https://atcoder.jp/contests/abc454/tasks/abc454_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どちらも、一番短い形に直してくらべる**

## 問題の要約

文字列の中の `(xx)` を `xx` に、`xx` を `(xx)` に変える操作を、何回でも行えます。A を B と同じにできるかを答えてください（長さの合計は 2×10^6 以下）。

## 考え方

2つの操作は、互いに**逆の操作**です。だから、A から C へ行けるなら、C から A へももどれます。

そこで、A も B も、`(xx) → xx` をできるだけ行って、**一番短い形**にします。どの順番で縮めても、最後の形は同じになります。その形が同じなら、A → 短い形 → B と行けます。違えば、できません。

### 縮め方

前から1文字ずつ**スタック**に入れます。`)` が来たとき、スタックの最後の3文字が `(xx` なら、`(xx)` ができたので、`xx` に変えます。`)` は入れず、`(` を取り除きます。

縮めた後に、また `)` が来れば、外側のかっこも続けて縮められます。

## 小さい例で確認

入力
```text
2
((xx))x
xxx
(x)x
xx
```

出力
```text
Yes
No
```

((xx)) は xx まで縮みますが、(x) は縮みません。

## コード

```python
import sys


def short(s):
    stack = []
    for c in s:
        if c == ")" and stack[-3:] == ["(", "x", "x"]:
            del stack[-3]
        else:
            stack.append(c)
    return stack


def main():
    data = sys.stdin.read().split()
    out = []
    for i in range(1, len(data), 2):
        out.append("Yes" if short(data[i]) == short(data[i + 1]) else "No")
    print("\n".join(out))


main()
```

計算量：O(|A| + |B|)

## 間違えやすいところ

- 文字列の置きかえ（replace）をくり返すと、かっこが深いときに、とても遅くなります。

## 覚えておきたいこと

逆にもどせる操作では、**両方を同じ「一番簡単な形」に直して**くらべる。
