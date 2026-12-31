# ABC141 E - Who Says a Pun?

[問題ページ](https://atcoder.jp/contests/abc141/tasks/abc141_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さで二分探索**

## 問題の要約

文字列 S の中に、重ならずに2回以上現れる文字列のうち、一番長いものの長さを求めてください。

- N ≤ 5000

## 考え方

長さ L の文字列が2回現れるなら、それを1文字短くしたものも2回現れます。だから、**長さ L で二分探索**できます。

長さ L で可能かどうかは、次のように調べます。

1. 長さ L の部分文字列を、左から順に全部見る
2. 辞書に「初めて現れた位置」を記録する
3. 同じものが前にあり、位置の差が L 以上（重ならない）なら可能

初めての位置だけを覚えておけばよいのは、それが一番離れているからです。

## 小さい例で確認

入力
```text
5
ababa
```

出力
```text
2
```

"ab" が1文字目と3文字目に現れます。長さ3の "aba" は重なってしまいます。

## コード

```python
N = int(input())
S = input()


def possible(L):
    first = {}  # 部分文字列 → 初めて現れた位置
    for i in range(N - L + 1):
        part = S[i:i + L]
        if part in first:
            if i - first[part] >= L:
                return True
        else:
            first[part] = i
    return False


ok, ng = 0, N
while ng - ok > 1:
    middle = (ok + ng) // 2
    if possible(middle):
        ok = middle
    else:
        ng = middle
print(ok)
```

計算量：O(N² log N)（ただし、文字列の切り出しはとても速い）

## 間違えやすいところ

- 重なっている場合は数えません。

## 覚えておきたいこと

「最も長い」を求めるとき、短くしても成り立つなら**二分探索**。
