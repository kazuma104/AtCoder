# ABC396 B - Card Pile

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：スタック**

## 問題の要約

0 のカードが 100 枚積まれています。Q 個の命令を行います。`1 x` は x を一番上に積む、`2` は一番上を取り除いて、その数を出力する、です。

## 考え方

後から入れたものを先に出すのは、**スタック**です。Python のリストの `append` と `pop` で作れます。

## 小さい例で確認

入力
```text
6
2
1 4
1 3
2
2
2
```

出力
```text
0
3
4
0
```

4 の上に 3 を積むので、3 が先に出ます。

## コード

```python
st = [0] * 100
for _ in range(int(input())):
    q = input().split()
    if q[0] == "1":
        st.append(int(q[1]))
    else:
        print(st.pop())
```

計算量：O(Q)

## 間違えやすいところ

- 最初に 0 が 100 枚あることを忘れないようにします。

## 覚えておきたいこと

積み重ねは `append` と `pop`。
