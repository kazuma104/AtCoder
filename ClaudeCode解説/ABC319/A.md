# ABC319 A - Legendary Players

[問題ページ](https://atcoder.jp/contests/abc319/tasks/abc319_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：名前からレートへの表**

## 問題の要約

問題文にある 10 人のプレイヤーの名前と、レートの表があります。名前 S が与えられるので、レートを出力してください。

## 考え方

名前 → レートの辞書を作って引きます。表は問題文から写します。

## 小さい例で確認

入力
```text
tourist
```

出力
```text
3858
```

表の 1 番目です。

## コード

```python
table = {
    "tourist": 3858, "ksun48": 3679, "Benq": 3658, "Um_nik": 3648,
    "apiad": 3638, "Stonefeang": 3630, "ecnerwala": 3613,
    "mnbvmar": 3555, "newbiedmy": 3516, "semiexp": 3481,
}
print(table[input()])
```

計算量：O(1)

## 間違えやすいところ

- 名前の大文字と小文字を正確に写します。

## 覚えておきたいこと

名前と値の対応は**辞書**。
