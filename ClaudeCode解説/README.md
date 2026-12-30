# Claude Code による解説

AtCoder の問題を Claude Code が解き、考え方から順に説明したものです。
自分で少し考えてから読むのがおすすめです。

ABC001～005 は全問、それ以外は C 問題以降を扱います。現在 106 問です。

- 解答は Python です。計算量の多い問題は PyPy での提出をおすすめします。各解説に注意を書いています。
- 問題ページのサンプルで確認しています。AtCoder への提出はしていないので、ジャッジの結果（AC）は未確認です。

## ABC001～010

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC001 A](ABC001/A.md) | 積雪深差 | 引き算 | [A.py](ABC001/A.py) |
| [ABC001 B](ABC001/B.md) | 視程の通報 | 条件分岐 | [B.py](ABC001/B.py) |
| [ABC001 C](ABC001/C.md) | 風力観測 | 小数を避ける | [C.py](ABC001/C.py) |
| [ABC001 D](ABC001/D.md) | 感雨時刻の整理 | いもす法 | [D.py](ABC001/D.py) |
| [ABC002 A](ABC002/A.md) | 正直者 | 最大値 | [A.py](ABC002/A.py) |
| [ABC002 B](ABC002/B.md) | 罠 | 文字列 | [B.py](ABC002/B.py) |
| [ABC002 C](ABC002/C.md) | 直訴 | 三角形の面積 | [C.py](ABC002/C.py) |
| [ABC002 D](ABC002/D.md) | 派閥 | bit全探索 | [D.py](ABC002/D.py) |
| [ABC003 A](ABC003/A.md) | AtCoder社の給料 | 期待値 | [A.py](ABC003/A.py) |
| [ABC003 B](ABC003/B.md) | AtCoderトランプ | 場合分け | [B.py](ABC003/B.py) |
| [ABC003 C](ABC003/C.md) | AtCoderプログラミング講座 | 貪欲法 | [C.py](ABC003/C.py) |
| [ABC003 D](ABC003/D.md) | AtCoder社の冬 | 包除原理 | [D.py](ABC003/D.py) |
| [ABC004 A](ABC004/A.md) | 流行 | 掛け算 | [A.py](ABC004/A.py) |
| [ABC004 B](ABC004/B.md) | 回転 | 配列の反転 | [B.py](ABC004/B.py) |
| [ABC004 C](ABC004/C.md) | 入れ替え | 周期 | [C.py](ABC004/C.py) |
| [ABC004 D](ABC004/D.md) | マーブル | 全探索 | [D.py](ABC004/D.py) |
| [ABC005 A](ABC005/A.md) | おいしいたこ焼きの作り方 | 割り算 | [A.py](ABC005/A.py) |
| [ABC005 B](ABC005/B.md) | おいしいたこ焼きの食べ方 | 最小値 | [B.py](ABC005/B.py) |
| [ABC005 C](ABC005/C.md) | おいしいたこ焼きの売り方 | 貪欲法 | [C.py](ABC005/C.py) |
| [ABC005 D](ABC005/D.md) | おいしいたこ焼きの焼き方 | 二次元累積和 | [D.py](ABC005/D.py) |
| [ABC006 C](ABC006/C.md) | スフィンクスのなぞなぞ | 式で考える | [C.py](ABC006/C.py) |
| [ABC006 D](ABC006/D.md) | トランプ挿入ソート | 最長増加部分列（LIS） | [D.py](ABC006/D.py) |
| [ABC007 C](ABC007/C.md) | 幅優先探索 | 幅優先探索（BFS） | [C.py](ABC007/C.py) |
| [ABC007 D](ABC007/D.md) | 禁止された数字 | 桁DPの考え方 | [D.py](ABC007/D.py) |
| [ABC008 C](ABC008/C.md) | コイン | 期待値の線形性 | [C.py](ABC008/C.py) |
| [ABC008 D](ABC008/D.md) | 金塊ゲーム | メモ化再帰 | [D.py](ABC008/D.py) |
| [ABC009 C](ABC009/C.md) | 辞書式順序ふたたび | 貪欲法 | [C.py](ABC009/C.py) |
| [ABC009 D](ABC009/D.md) | 漸化式 | 行列累乗 | [D.py](ABC009/D.py) |
| [ABC010 C](ABC010/C.md) | 浮気調査 | 距離の計算 | [C.py](ABC010/C.py) |
| [ABC010 D](ABC010/D.md) | 浮気予防 | 最大流・最小カット | [D.py](ABC010/D.py) |

## ABC011～020

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC011 C](ABC011/C.md) | 123引き算 | DP | [C.py](ABC011/C.py) |
| [ABC011 D](ABC011/D.md) | 大ジャンプ | 組み合わせと確率 | [D.py](ABC011/D.py) |
| [ABC012 C](ABC012/C.md) | 九九足し算 | 全探索 | [C.py](ABC012/C.py) |
| [ABC012 D](ABC012/D.md) | バスと避けられない運命 | ワーシャル・フロイド法 | [D.py](ABC012/D.py) |
| [ABC013 C](ABC013/C.md) | 節制 | 片方を決め打ち | [C.py](ABC013/C.py) |
| [ABC013 D](ABC013/D.md) | 阿弥陀 | 周期（巡回） | [D.py](ABC013/D.py) |
| [ABC014 C](ABC014/C.md) | AtColor | いもす法 | [C.py](ABC014/C.py) |
| [ABC014 D](ABC014/D.md) | 閉路 | 最小共通祖先（LCA） | [D.py](ABC014/D.py) |
| [ABC015 C](ABC015/C.md) | 高橋くんのバグ探し | 全探索 | [C.py](ABC015/C.py) |
| [ABC015 D](ABC015/D.md) | 高橋くんの苦悩 | ナップサックDP | [D.py](ABC015/D.py) |
| [ABC016 C](ABC016/C.md) | 友達の友達 | グラフ・集合 | [C.py](ABC016/C.py) |
| [ABC016 D](ABC016/D.md) | 一刀両断 | 線分の交差判定 | [D.py](ABC016/D.py) |
| [ABC017 C](ABC017/C.md) | ハイスコア | いもす法・逆から考える | [C.py](ABC017/C.py) |
| [ABC017 D](ABC017/D.md) | サプリメント | DP + しゃくとり法 | [D.py](ABC017/D.py) |
| [ABC018 C](ABC018/C.md) | 菱型カウント | 多始点BFS | [C.py](ABC018/C.py) |
| [ABC018 D](ABC018/D.md) | バレンタインデー | 全探索 + 貪欲法 | [D.py](ABC018/D.py) |
| [ABC019 C](ABC019/C.md) | 高橋くんと魔法の箱 | 代表の形にそろえる | [C.py](ABC019/C.py) |
| [ABC019 D](ABC019/D.md) | 高橋くんと木の直径 | 木の直径（インタラクティブ） | [D.py](ABC019/D.py) |
| [ABC020 C](ABC020/C.md) | 壁抜け | 二分探索 + ダイクストラ法 | [C.py](ABC020/C.py) |
| [ABC020 D](ABC020/D.md) | LCM Rush | 約数と包除原理 | [D.py](ABC020/D.py) |

## ABC021～030

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC021 C](ABC021/C.md) | 正直者の高橋くん | BFS で最短経路の数え上げ | [C.py](ABC021/C.py) |
| [ABC021 D](ABC021/D.md) | 多重ループ | 重複組み合わせ | [D.py](ABC021/D.py) |
| [ABC022 C](ABC022/C.md) | Blue Bird | ワーシャル・フロイド法 | [C.py](ABC022/C.py) |
| [ABC022 D](ABC022/D.md) | Big Bang | 重心を使う | [D.py](ABC022/D.py) |
| [ABC023 C](ABC023/C.md) | 収集王 | 数え上げ | [C.py](ABC023/C.py) |
| [ABC023 D](ABC023/D.md) | 射撃王 | 二分探索 + 貪欲法 | [D.py](ABC023/D.py) |
| [ABC024 C](ABC024/C.md) | 民族大移動 | 区間を広げる | [C.py](ABC024/C.py) |
| [ABC024 D](ABC024/D.md) | 動的計画法 | 式変形と逆元 | [D.py](ABC024/D.py) |
| [ABC025 C](ABC025/C.md) | 双子と○×ゲーム | ゲーム木の探索（ミニマックス） | [C.py](ABC025/C.py) |
| [ABC025 D](ABC025/D.md) | 25個の整数 | bitDP | [D.py](ABC025/D.py) |
| [ABC026 C](ABC026/C.md) | 高橋君の給料 | 木の再帰 | [C.py](ABC026/C.py) |
| [ABC026 D](ABC026/D.md) | 高橋君ボール1号 | 二分探索（実数） | [D.py](ABC026/D.py) |
| [ABC027 C](ABC027/C.md) | 倍々ゲーム | ゲームの必勝法 | [C.py](ABC027/C.py) |
| [ABC027 D](ABC027/D.md) | ロボット | 貪欲法 | [D.py](ABC027/D.py) |
| [ABC028 C](ABC028/C.md) | 数を3つ選ぶマン | 全探索 | [C.py](ABC028/C.py) |
| [ABC028 D](ABC028/D.md) | 乱数生成 | 確率の場合分け | [D.py](ABC028/D.py) |
| [ABC029 C](ABC029/C.md) | Brute-force Attack | 全列挙 | [C.py](ABC029/C.py) |
| [ABC029 D](ABC029/D.md) | 1 | 桁ごとに数える | [D.py](ABC029/D.py) |
| [ABC030 C](ABC030/C.md) | 飛行機乗り | 貪欲法 | [C.py](ABC030/C.py) |
| [ABC030 D](ABC030/D.md) | へんてこ辞書 | ループの利用 | [D.py](ABC030/D.py) |

## ABC031～040

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC031 C](ABC031/C.md) | 数列ゲーム | 全探索 | [C.py](ABC031/C.py) |
| [ABC031 D](ABC031/D.md) | 語呂合わせ | 深さ優先探索 | [D.py](ABC031/D.py) |
| [ABC032 C](ABC032/C.md) | 列 | しゃくとり法 | [C.py](ABC032/C.py) |
| [ABC032 D](ABC032/D.md) | ナップサック問題 | ナップサック（3通りの解き方） | [D.py](ABC032/D.py) |
| [ABC033 C](ABC033/C.md) | 数式の書き換え | 式の性質 | [C.py](ABC033/C.py) |
| [ABC033 D](ABC033/D.md) | 三角形の分類 | 角度のソート | [D.py](ABC033/D.py) |
| [ABC034 C](ABC034/C.md) | 経路 | 組み合わせ | [C.py](ABC034/C.py) |
| [ABC034 D](ABC034/D.md) | 食塩水 | 平均の最大化（二分探索） | [D.py](ABC034/D.py) |
| [ABC035 C](ABC035/C.md) | オセロ | いもす法 | [C.py](ABC035/C.py) |
| [ABC035 D](ABC035/D.md) | トレジャーハント | ダイクストラ法を2回 | [D.py](ABC035/D.py) |
| [ABC036 C](ABC036/C.md) | 座圧 | 座標圧縮 | [C.py](ABC036/C.py) |
| [ABC036 D](ABC036/D.md) | 塗り絵 | 木DP | [D.py](ABC036/D.py) |
| [ABC037 C](ABC037/C.md) | 総和 | 累積和 | [C.py](ABC037/C.py) |
| [ABC037 D](ABC037/D.md) | 経路 | 順番を決めて DP | [D.py](ABC037/D.py) |
| [ABC038 C](ABC038/C.md) | 単調増加 | 連続する区間の数え上げ | [C.py](ABC038/C.py) |
| [ABC038 D](ABC038/D.md) | プレゼント | 並べ替え + LIS | [D.py](ABC038/D.py) |
| [ABC039 C](ABC039/C.md) | ピアニスト高橋君 | パターンの照合 | [C.py](ABC039/C.py) |
| [ABC039 D](ABC039/D.md) | 画像処理高橋君 | 逆向きに復元 | [D.py](ABC039/D.py) |
| [ABC040 C](ABC040/C.md) | 柱柱柱柱柱 | DP | [C.py](ABC040/C.py) |
| [ABC040 D](ABC040/D.md) | 道路の老朽化対策について | Union-Find + 質問の並べ替え | [D.py](ABC040/D.py) |

## ABC041～050

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC041 C](ABC041/C.md) | 背の順 | 番号つきの並べ替え | [C.py](ABC041/C.py) |
| [ABC041 D](ABC041/D.md) | 徒競走 | bitDP | [D.py](ABC041/D.py) |
| [ABC042 C](ABC042/C.md) | こだわり者いろはちゃん | 全探索 | [C.py](ABC042/C.py) |
| [ABC042 D](ABC042/D.md) | いろはちゃんとマス目 | 組み合わせの足し算 | [D.py](ABC042/D.py) |
| [ABC043 C](ABC043/C.md) | いっしょ | 全探索 | [C.py](ABC043/C.py) |
| [ABC043 D](ABC043/D.md) | アンバランス | 言い換え | [D.py](ABC043/D.py) |

## ABC171～180

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC171 D](ABC171/D.md) | Replacing | 個数で管理する | [D.py](ABC171/D.py) |
| [ABC172 D](ABC172/D.md) | Sum of Divisors | 足す順番を入れ替える | [D.py](ABC172/D.py) |
| [ABC173 D](ABC173/D.md) | Chat in a Circle | 貪欲法 | [D.py](ABC173/D.py) |
| [ABC174 D](ABC174/D.md) | Alter Altar | 最終形から考える | [D.py](ABC174/D.py) |
| [ABC175 D](ABC175/D.md) | Moving Piece | ループ（周期）を利用する | [D.py](ABC175/D.py) |
| [ABC176 D](ABC176/D.md) | Wizard in Maze | 0-1 BFS | [D.py](ABC176/D.py) |
| [ABC177 D](ABC177/D.md) | Friends | Union-Find | [D.py](ABC177/D.py) |
| [ABC178 D](ABC178/D.md) | Redistribution | DP + 累積和 | [D.py](ABC178/D.py) |
| [ABC179 D](ABC179/D.md) | Leaping Tak | DP + 累積和 | [D.py](ABC179/D.py) |
| [ABC179 E](ABC179/E.md) | Sequence Sum | ループ（周期）を見つける | [E.py](ABC179/E.py) |
