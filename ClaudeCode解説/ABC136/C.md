# ABC136 C - Build Stairs

[問題ページ](https://atcoder.jp/contests/abc136/tasks/abc136_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

N 個のマスの高さを、それぞれ「1 低くする」か「そのまま」にできます。左から右へ、下がらないようにできるか判定してください。

- N ≤ 10^5

## 考え方

左から順に見ます。後のマスが楽になるように、**できるだけ低く**しておくのが最善です。

- 前のマスより高い → 1 低くしても前以上なので、低くする
- 前のマスと同じ → そのまま
- 前のマスより低い → 不可能

## 小さい例で確認

入力
```text
4
2 3 2 2
```

出力
```text
Yes
```

1, 2, 2, 2 とできます。

## コード

```python
N = int(input())
H = list(map(int, input().split()))

before = 0
ok = True
for h in H:
    if h > before:
        before = h - 1  # 1 低くする
    elif h < before:
        ok = False
        break
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- 必要になってから低くするのではなく、低くできるときに必ず低くしておきます。

## 覚えておきたいこと

左から決めるときは、**後ろが楽になる方**を選ぶ。
