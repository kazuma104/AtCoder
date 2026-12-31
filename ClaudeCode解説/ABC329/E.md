# ABC329 E - Stamp

[問題ページ](https://atcoder.jp/contests/abc329/tasks/abc329_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に押したスタンプから、はがしていく**

## 問題の要約

「#」が N 個並んだ文字列の、連続する M 文字を T に置きかえる操作を何回か行って、S にできるか判定してください。

- N ≤ 2×10^5、M ≤ 5

## 考え方

最後に押したスタンプは、S の中に T がそのまま残っています。そこで、**逆から**考えます。

1. S の中で、T とぴったり合う場所を見つけ、M 文字を「?」（何でもよい）に変える（スタンプをはがす）
2. 「?」はどの文字とも合うとして、また T と合う場所を見つけ、「?」に変える
3. 全部が「?」になれば Yes

はがした場所の近くだけ、新しく合うようになる可能性があります。だから、はがすたびに、まわりの `2M − 1` か所を調べ直せばよいです。同じ場所を2回はがす必要はないので、全体で O(N M²) です。

## 小さい例で確認

入力
```text
7 3
ABCBABC
ABC
```

出力
```text
Yes
```

右と左の ABC をはがすと、残りは ???B??? なので、もう1つはがせます。

## コード

```python
def main():
    N, M = map(int, input().split())
    S = list(input())
    T = input()
    done = [False] * N

    def match(i):
        for j in range(M):
            if S[i + j] != "?" and S[i + j] != T[j]:
                return False
        return True

    stack = [i for i in range(N - M + 1) if match(i)]
    for i in stack:
        done[i] = True
    while stack:
        i = stack.pop()
        for j in range(i, i + M):
            S[j] = "?"
        for k in range(max(0, i - M + 1), min(N - M, i + M - 1) + 1):
            if not done[k] and match(k):
                done[k] = True
                stack.append(k)
    print("Yes" if all(c == "?" for c in S) else "No")


main()
```

計算量：O(N M²)

## 間違えやすいところ

- 前から順に押していくと、後で上書きされる部分をどうするか決められません。

## 覚えておきたいこと

上書きの操作は、**最後の操作から逆に**たどると、決めやすい。
