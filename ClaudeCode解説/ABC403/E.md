# ABC403 E - Forbidden Prefix

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：トライ木の頂点に、数えている個数を持つ**

## 問題の要約

文字列の集まり X, Y があります。1つずつ X か Y に加えていき、そのたびに、「Y の文字列のうち、X のどの文字列も先頭部分に持たないもの」の個数を答えてください。

- 文字列の長さの合計 ≤ 5×10^5

## 考え方

文字列の先頭部分は、**トライ木**の頂点で表せます。Y の文字列は、X の文字列の頂点を通ったらだめになります。

頂点ごとに次を持ちます。

- `dead` = X の文字列の終わりかどうか
- `alive` = この頂点を通る（まだだめになっていない）Y の文字列の個数

操作は、

- **Y に s を加える**：s の道をたどり、途中に dead があれば何もしない。なければ、道の頂点の alive を全部 1 増やし、答えも 1 増やす
- **X に s を加える**：s の道をたどり、途中に dead があれば何もしない。なければ、終わりの頂点を dead にする。そこを通っていた `alive` 個がだめになるので、答えから引き、道の頂点の alive からも引く

## 小さい例で確認

入力
```text
4
1 at
2 watcoder
2 atcoder
1 wa
```

出力
```text
0
1
1
0
```

atcoder は at で始まるので数えません。wa が加わると watcoder もだめになります。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    go = {}  # 頂点 * 128 + 文字 -> 次の頂点
    alive = [0]
    dead = [False]
    ans = 0
    out = []
    for i in range(1, len(data), 2):
        path = [0]
        v = 0
        ok = True
        for c in data[i + 1].encode():
            key = v * 128 + c
            v = go.get(key)
            if v is None:
                v = len(alive)
                go[key] = v
                alive.append(0)
                dead.append(False)
            if dead[v]:
                ok = False
                break
            path.append(v)
        if ok:
            if data[i] == "1":
                dead[v] = True
                change = -alive[v]
            else:
                change = 1
            for v in path:
                alive[v] += change
            ans += change
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(長さの合計)

## 間違えやすいところ

- 一度だめになった Y の文字列を、もう一度引かないようにします。

## 覚えておきたいこと

「先頭部分が一致」は**トライ木**。頂点ごとに個数を持てば、まとめて引ける。
