# Claude Code による解説

AtCoder の問題を Claude Code が解き、考え方から順に説明したものです。
自分で少し考えてから読むのがおすすめです。

ABC001～005 は全問、それ以外は C 問題以降を扱います。現在 456 問です。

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
| [ABC044 C](ABC044/C.md) | 高橋君とカード | DP（平均の言い換え） | [C.py](ABC044/C.py) |
| [ABC044 D](ABC044/D.md) | 桁和 | √N で場合分け | [D.py](ABC044/D.py) |
| [ABC045 C](ABC045/C.md) | たくさんの数式 | bit全探索 | [C.py](ABC045/C.py) |
| [ABC045 D](ABC045/D.md) | すぬけ君の塗り絵 | 必要な場所だけ数える | [D.py](ABC045/D.py) |
| [ABC046 C](ABC046/C.md) | AtCoDeerくんと選挙速報 | 貪欲法 | [C.py](ABC046/C.py) |
| [ABC046 D](ABC046/D.md) | AtCoDeerくんと変なじゃんけん | 貪欲法 | [D.py](ABC046/D.py) |
| [ABC047 C](ABC047/C.md) | 一次元リバーシ | 変わり目を数える | [C.py](ABC047/C.py) |
| [ABC047 D](ABC047/D.md) | 高橋君と見えざる手 | 値上がりの最大を数える | [D.py](ABC047/D.py) |
| [ABC048 C](ABC048/C.md) | Boxes and Candies | 貪欲法 | [C.py](ABC048/C.py) |
| [ABC048 D](ABC048/D.md) | An Ordinary Game | ゲームの偶奇 | [D.py](ABC048/D.py) |
| [ABC049 C](ABC049/C.md) | 白昼夢 | 後ろから調べる | [C.py](ABC049/C.py) |
| [ABC049 D](ABC049/D.md) | 連結 | Union-Find を2つ | [D.py](ABC049/D.py) |
| [ABC050 C](ABC050/C.md) | Lining Up | 場合の数 | [C.py](ABC050/C.py) |
| [ABC050 D](ABC050/D.md) | Xor Sum | 桁ごとの DP | [D.py](ABC050/D.py) |

## ABC051～060

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC051 C](ABC051/C.md) | Back and Forth | 作り方を考える | [C.py](ABC051/C.py) |
| [ABC051 D](ABC051/D.md) | Candidates of No Shortest Paths | ワーシャル・フロイド法 | [D.py](ABC051/D.py) |
| [ABC052 C](ABC052/C.md) | Factors of Factorial | 素因数分解 | [C.py](ABC052/C.py) |
| [ABC052 D](ABC052/D.md) | Walk and Teleport | 貪欲法 | [D.py](ABC052/D.py) |
| [ABC053 C](ABC053/C.md) | X: Yet Another Die Game | 規則を見つける | [C.py](ABC053/C.py) |
| [ABC053 D](ABC053/D.md) | Card Eater | 偶奇に注目 | [D.py](ABC053/D.py) |
| [ABC054 C](ABC054/C.md) | One-stroke Path | 順列の全探索 | [C.py](ABC054/C.py) |
| [ABC054 D](ABC054/D.md) | Mixing Experiment | ナップサックDP | [D.py](ABC054/D.py) |
| [ABC055 C](ABC055/C.md) | Scc Puzzle | 場合分け | [C.py](ABC055/C.py) |
| [ABC055 D](ABC055/D.md) | Menagerie | 最初の2つを決め打ち | [D.py](ABC055/D.py) |
| [ABC056 C](ABC056/C.md) | Go Home | 貪欲法の考え方 | [C.py](ABC056/C.py) |
| [ABC056 D](ABC056/D.md) | No Need | 部分和 + 二分探索 | [D.py](ABC056/D.py) |
| [ABC057 C](ABC057/C.md) | Digits in Multiplication | 約数の全列挙 | [C.py](ABC057/C.py) |
| [ABC057 D](ABC057/D.md) | Maximum Average Sets | 並べ替え + 組み合わせ | [D.py](ABC057/D.py) |
| [ABC058 C](ABC058/C.md) | 怪文書 | 文字の個数の最小 | [C.py](ABC058/C.py) |
| [ABC058 D](ABC058/D.md) | 井井井 | 寄与を数える | [D.py](ABC058/D.py) |
| [ABC059 C](ABC059/C.md) | Sequence | 2通り試す貪欲法 | [C.py](ABC059/C.py) |
| [ABC059 D](ABC059/D.md) | Alice&Brown | 実験して規則を見つける | [D.py](ABC059/D.py) |
| [ABC060 C](ABC060/C.md) | Sentou | 区間の重なり | [C.py](ABC060/C.py) |
| [ABC060 D](ABC060/D.md) | Simple Knapsack | 重さの種類が少ないナップサック | [D.py](ABC060/D.py) |

## ABC061～070

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC061 C](ABC061/C.md) | Big Array | まとめて数える | [C.py](ABC061/C.py) |
| [ABC061 D](ABC061/D.md) | Score Attack | ベルマン・フォード法 | [D.py](ABC061/D.py) |
| [ABC062 C](ABC062/C.md) | Chocolate Bar | 全探索 + 場合分け | [C.py](ABC062/C.py) |
| [ABC062 D](ABC062/D.md) | 3N Numbers | 境目を決める + ヒープ | [D.py](ABC062/D.py) |
| [ABC063 C](ABC063/C.md) | Bugged | 倍数の条件 | [C.py](ABC063/C.py) |
| [ABC063 D](ABC063/D.md) | Widespread | 二分探索 | [D.py](ABC063/D.py) |
| [ABC064 C](ABC064/C.md) | Colorful Leaderboard | 場合分け | [C.py](ABC064/C.py) |
| [ABC064 D](ABC064/D.md) | Insertion | かっこ列の基本 | [D.py](ABC064/D.py) |
| [ABC065 C](ABC065/C.md) | Reconciled? | 順列と場合分け | [C.py](ABC065/C.py) |
| [ABC065 D](ABC065/D.md) | Built? | 最小全域木（辺を減らす） | [D.py](ABC065/D.py) |
| [ABC066 C](ABC066/C.md) | pushpush | 両端キュー | [C.py](ABC066/C.py) |
| [ABC066 D](ABC066/D.md) | 11 | 重複を引く | [D.py](ABC066/D.py) |
| [ABC067 C](ABC067/C.md) | Splitting Pile | 累積和 | [C.py](ABC067/C.py) |
| [ABC067 D](ABC067/D.md) | Fennec VS. Snuke | 2点からの距離 | [D.py](ABC067/D.py) |
| [ABC068 C](ABC068/C.md) | Cat Snuke and a Voyage | 集合の共通部分 | [C.py](ABC068/C.py) |
| [ABC068 D](ABC068/D.md) | Decrease (Contestant ver.) | 逆から作る | [D.py](ABC068/D.py) |
| [ABC069 C](ABC069/C.md) | 4-adjacent | 個数で判定 | [C.py](ABC069/C.py) |
| [ABC069 D](ABC069/D.md) | Grid Coloring | 蛇の形に塗る | [D.py](ABC069/D.py) |
| [ABC070 C](ABC070/C.md) | Multiple Clocks | 最小公倍数 | [C.py](ABC070/C.py) |
| [ABC070 D](ABC070/D.md) | Transit Tree Path | 根からの距離 | [D.py](ABC070/D.py) |

## ABC071～080

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC071 C](ABC071/C.md) | Make a Rectangle | 並べ替え + 貪欲法 | [C.py](ABC071/C.py) |
| [ABC071 D](ABC071/D.md) | Coloring Dominoes | 左から決める | [D.py](ABC071/D.py) |
| [ABC072 C](ABC072/C.md) | Together | 影響する先に加える | [C.py](ABC072/C.py) |
| [ABC072 D](ABC072/D.md) | Derangement | 貪欲法 | [D.py](ABC072/D.py) |
| [ABC073 C](ABC073/C.md) | Write and Erase | 集合 | [C.py](ABC073/C.py) |
| [ABC073 D](ABC073/D.md) | joisino's travel | 最短経路 + 順列 | [D.py](ABC073/D.py) |
| [ABC074 C](ABC074/C.md) | Sugar Water | 全探索 | [C.py](ABC074/C.py) |
| [ABC074 D](ABC074/D.md) | Restoring Road Network | 最短距離の表から復元 | [D.py](ABC074/D.py) |
| [ABC075 C](ABC075/C.md) | Bridge | 辺を除いて連結か調べる | [C.py](ABC075/C.py) |
| [ABC075 D](ABC075/D.md) | Axis-Parallel Rectangle | 座標の候補をしぼる | [D.py](ABC075/D.py) |
| [ABC076 C](ABC076/C.md) | Dubious Document 2 | 全部の位置を試す | [C.py](ABC076/C.py) |
| [ABC076 D](ABC076/D.md) | AtCoder Express | 速度の上限を求める | [D.py](ABC076/D.py) |
| [ABC077 C](ABC077/C.md) | Snuke Festival | 真ん中を固定 + 二分探索 | [C.py](ABC077/C.py) |
| [ABC077 D](ABC077/D.md) | Small Multiple | 01-BFS（余りのグラフ） | [D.py](ABC077/D.py) |
| [ABC078 C](ABC078/C.md) | HSI | 期待値 | [C.py](ABC078/C.py) |
| [ABC078 D](ABC078/D.md) | ABS | ゲームを後ろから考える | [D.py](ABC078/D.py) |
| [ABC079 C](ABC079/C.md) | Train Ticket | bit全探索 | [C.py](ABC079/C.py) |
| [ABC079 D](ABC079/D.md) | Wall | ワーシャル・フロイド法 | [D.py](ABC079/D.py) |
| [ABC080 C](ABC080/C.md) | Shopping Street | bit全探索 | [C.py](ABC080/C.py) |
| [ABC080 D](ABC080/D.md) | Recording | いもす法（チャンネルごとにまとめる） | [D.py](ABC080/D.py) |

## ABC081～090

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC081 C](ABC081/C.md) | Not so Diverse | 個数の少ないものから | [C.py](ABC081/C.py) |
| [ABC081 D](ABC081/D.md) | Non-decreasing | 符号をそろえる | [D.py](ABC081/D.py) |
| [ABC082 C](ABC082/C.md) | Good Sequence | 個数を数える | [C.py](ABC082/C.py) |
| [ABC082 D](ABC082/D.md) | FT Robot | x と y を分ける DP | [D.py](ABC082/D.py) |
| [ABC083 C](ABC083/C.md) | Multiple Gift | 2倍がいちばん遅い | [C.py](ABC083/C.py) |
| [ABC083 D](ABC083/D.md) | Wide Flip | 境目に注目 | [D.py](ABC083/D.py) |
| [ABC084 C](ABC084/C.md) | Special Trains | 順番に計算する | [C.py](ABC084/C.py) |
| [ABC084 D](ABC084/D.md) | 2017-like Number | 素数の表 + 累積和 | [D.py](ABC084/D.py) |
| [ABC085 C](ABC085/C.md) | Otoshidama | 全探索 | [C.py](ABC085/C.py) |
| [ABC085 D](ABC085/D.md) | Katana Thrower | 貪欲法 | [D.py](ABC085/D.py) |
| [ABC086 C](ABC086/C.md) | Traveling | 距離と偶奇 | [C.py](ABC086/C.py) |
| [ABC086 D](ABC086/D.md) | Checker | 二次元累積和 | [D.py](ABC086/D.py) |
| [ABC087 C](ABC087/C.md) | Candies | 曲がる場所を全部試す | [C.py](ABC087/C.py) |
| [ABC087 D](ABC087/D.md) | People on a Line | グラフで位置を決める | [D.py](ABC087/D.py) |
| [ABC088 C](ABC088/C.md) | Takahashi's Information | 1つ決めると全部決まる | [C.py](ABC088/C.py) |
| [ABC088 D](ABC088/D.md) | Grid Repainting | BFS | [D.py](ABC088/D.py) |
| [ABC089 C](ABC089/C.md) | March | 種類ごとに数えて組み合わせ | [C.py](ABC089/C.py) |
| [ABC089 D](ABC089/D.md) | Practical Skill Test | 飛び飛びの累積和 | [D.py](ABC089/D.py) |
| [ABC090 C](ABC090/C.md) | Flip,Flip, and Flip...... | 端の場合分け | [C.py](ABC090/C.py) |
| [ABC090 D](ABC090/D.md) | Remainder Reminder | 割る数を固定する | [D.py](ABC090/D.py) |

## ABC091～100

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC091 C](ABC091/C.md) | 2D Plane 2N Points | 貪欲法 | [C.py](ABC091/C.py) |
| [ABC091 D](ABC091/D.md) | Two Sequences | 桁ごとに考える | [D.py](ABC091/D.py) |
| [ABC092 C](ABC092/C.md) | Traveling Plan | 差分だけ計算する | [C.py](ABC092/C.py) |
| [ABC092 D](ABC092/D.md) | Grid Components | 作り方を考える | [D.py](ABC092/D.py) |
| [ABC093 C](ABC093/C.md) | Same Integers | 合計で考える | [C.py](ABC093/C.py) |
| [ABC093 D](ABC093/D.md) | Worst Case | 場合分けの式 | [D.py](ABC093/D.py) |
| [ABC094 C](ABC094/C.md) | Many Medians | 並べ替えて真ん中を見る | [C.py](ABC094/C.py) |
| [ABC094 D](ABC094/D.md) | Binomial Coefficients | 二項係数の性質 | [D.py](ABC094/D.py) |
| [ABC095 C](ABC095/C.md) | Half and Half | 全探索 | [C.py](ABC095/C.py) |
| [ABC095 D](ABC095/D.md) | Static Sushi | 両側の累積和 | [D.py](ABC095/D.py) |
| [ABC096 C](ABC096/C.md) | Grid Repainting 2 | 隣を調べる | [C.py](ABC096/C.py) |
| [ABC096 D](ABC096/D.md) | Five, Five Everywhere | 余りをそろえる | [D.py](ABC096/D.py) |
| [ABC097 C](ABC097/C.md) | K-th Substring | 短い文字列だけ調べる | [C.py](ABC097/C.py) |
| [ABC097 D](ABC097/D.md) | Equals | Union-Find | [D.py](ABC097/D.py) |
| [ABC098 C](ABC098/C.md) | Attention | 累積和 | [C.py](ABC098/C.py) |
| [ABC098 D](ABC098/D.md) | Xor Sum 2 | しゃくとり法 | [D.py](ABC098/D.py) |
| [ABC099 C](ABC099/C.md) | Strange Bank | DP | [C.py](ABC099/C.py) |
| [ABC099 D](ABC099/D.md) | Good Grid | 種類をまとめる | [D.py](ABC099/D.py) |
| [ABC100 C](ABC100/C.md) | *3 or /2 | 2で割れる回数 | [C.py](ABC100/C.py) |
| [ABC100 D](ABC100/D.md) | Patisserie ABC | 符号を全部試す | [D.py](ABC100/D.py) |

## ABC101～110

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC101 C](ABC101/C.md) | Minimization | 切り上げの割り算 | [C.py](ABC101/C.py) |
| [ABC101 D](ABC101/D.md) | Snuke Numbers | 候補をしぼる | [D.py](ABC101/D.py) |
| [ABC102 C](ABC102/C.md) | Linear Approximation | 中央値 | [C.py](ABC102/C.py) |
| [ABC102 D](ABC102/D.md) | Equal Cut | 真ん中を固定 + しゃくとり | [D.py](ABC102/D.py) |
| [ABC103 C](ABC103/C.md) | Modulo Summation | 作れる最大の余り | [C.py](ABC103/C.py) |
| [ABC103 D](ABC103/D.md) | Islands War | 区間スケジューリング | [D.py](ABC103/D.py) |
| [ABC104 C](ABC104/C.md) | All Green | bit全探索 + 貪欲法 | [C.py](ABC104/C.py) |
| [ABC104 D](ABC104/D.md) | We Love ABC | 状態のDP | [D.py](ABC104/D.py) |
| [ABC105 C](ABC105/C.md) | Base -2 Number | −2進数 | [C.py](ABC105/C.py) |
| [ABC105 D](ABC105/D.md) | Candy Distribution | 累積和の余り | [D.py](ABC105/D.py) |
| [ABC106 C](ABC106/C.md) | To Infinity | 1 だけ増えない | [C.py](ABC106/C.py) |
| [ABC106 D](ABC106/D.md) | AtCoder Express 2 | 二次元累積和 | [D.py](ABC106/D.py) |
| [ABC107 C](ABC107/C.md) | Candles | 連続する K 本 | [C.py](ABC107/C.py) |
| [ABC107 D](ABC107/D.md) | Median of Medians | 二分探索 + 個数を数える | [D.py](ABC107/D.py) |
| [ABC108 C](ABC108/C.md) | Triangular Relationship | 余りで場合分け | [C.py](ABC108/C.py) |
| [ABC108 D](ABC108/D.md) | All Your Paths are Different Lengths | 2進数で作る | [D.py](ABC108/D.py) |
| [ABC109 C](ABC109/C.md) | Skip | 最大公約数 | [C.py](ABC109/C.py) |
| [ABC109 D](ABC109/D.md) | Make Them Even | 端に寄せる | [D.py](ABC109/D.py) |
| [ABC110 C](ABC110/C.md) | String Transformation | 1対1の対応 | [C.py](ABC110/C.py) |
| [ABC110 D](ABC110/D.md) | Factorization | 重複組み合わせ | [D.py](ABC110/D.py) |

## ABC111～120

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC111 C](ABC111/C.md) | /\/\/\/ | 1番多いものと2番目 | [C.py](ABC111/C.py) |
| [ABC111 D](ABC111/D.md) | Robot Arms | 2の累乗の腕 | [D.py](ABC111/D.py) |
| [ABC112 C](ABC112/C.md) | Pyramid | 全探索 | [C.py](ABC112/C.py) |
| [ABC112 D](ABC112/D.md) | Partition | 約数の全列挙 | [D.py](ABC112/D.py) |
| [ABC113 C](ABC113/C.md) | ID | 並べ替え + 番号付け | [C.py](ABC113/C.py) |
| [ABC113 D](ABC113/D.md) | Number of Amidakuji | 1段ずつのDP | [D.py](ABC113/D.py) |
| [ABC114 C](ABC114/C.md) | 755 | 全部作る | [C.py](ABC114/C.py) |
| [ABC114 D](ABC114/D.md) | 756 | 約数の個数の公式 | [D.py](ABC114/D.py) |
| [ABC115 C](ABC115/C.md) | Christmas Eve | 並べ替え | [C.py](ABC115/C.py) |
| [ABC115 D](ABC115/D.md) | Christmas | 再帰 | [D.py](ABC115/D.py) |
| [ABC116 C](ABC116/C.md) | Grand Garden | 増えた分だけ足す | [C.py](ABC116/C.py) |
| [ABC116 D](ABC116/D.md) | Various Sushi | 貪欲法 + 入れ替え | [D.py](ABC116/D.py) |
| [ABC117 C](ABC117/C.md) | Streamline | 間の大きい所で分ける | [C.py](ABC117/C.py) |
| [ABC117 D](ABC117/D.md) | XXOR | 上の桁から決める | [D.py](ABC117/D.py) |
| [ABC118 C](ABC118/C.md) | Monsters Battle Royale | 最大公約数 | [C.py](ABC118/C.py) |
| [ABC118 D](ABC118/D.md) | Match Matching | DP + 復元 | [D.py](ABC118/D.py) |
| [ABC119 C](ABC119/C.md) | Synthetic Kadomatsu | 4進数の全探索 | [C.py](ABC119/C.py) |
| [ABC119 D](ABC119/D.md) | Lazy Faith | 二分探索 + 場合分け | [D.py](ABC119/D.py) |
| [ABC120 C](ABC120/C.md) | Unification | 残るものを考える | [C.py](ABC120/C.py) |
| [ABC120 D](ABC120/D.md) | Decayed Bridges | 逆から Union-Find | [D.py](ABC120/D.py) |

## ABC121～130

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC121 C](ABC121/C.md) | Energy Drink Collector | 貪欲法 | [C.py](ABC121/C.py) |
| [ABC121 D](ABC121/D.md) | XOR World | XOR の累積 | [D.py](ABC121/D.py) |
| [ABC122 C](ABC122/C.md) | GeT AC | 累積和 | [C.py](ABC122/C.py) |
| [ABC122 D](ABC122/D.md) | We Like AGC | 最後の3文字を覚えるDP | [D.py](ABC122/D.py) |
| [ABC123 C](ABC123/C.md) | Five Transportations | 一番狭い所 | [C.py](ABC123/C.py) |
| [ABC123 D](ABC123/D.md) | Cake 123 | 上位だけを調べる | [D.py](ABC123/D.py) |
| [ABC124 C](ABC124/C.md) | Coloring Colorfully | 2通りの完成形 | [C.py](ABC124/C.py) |
| [ABC124 D](ABC124/D.md) | Handstand | かたまりにまとめる | [D.py](ABC124/D.py) |
| [ABC125 C](ABC125/C.md) | GCD on Blackboard | 前後からの累積 | [C.py](ABC125/C.py) |
| [ABC125 D](ABC125/D.md) | Flipping Signs | 負の数の個数の偶奇 | [D.py](ABC125/D.py) |
| [ABC126 C](ABC126/C.md) | Dice and Coin | 確率 | [C.py](ABC126/C.py) |
| [ABC126 D](ABC126/D.md) | Even Relation | 根からの距離の偶奇 | [D.py](ABC126/D.py) |
| [ABC126 E](ABC126/E.md) | 1 or 2 | Union-Find | [E.py](ABC126/E.py) |
| [ABC126 F](ABC126/F.md) | XOR Matching | 左右対称に並べる | [F.py](ABC126/F.py) |
| [ABC127 C](ABC127/C.md) | Prison | 区間の共通部分 | [C.py](ABC127/C.py) |
| [ABC127 D](ABC127/D.md) | Integer Cards | まとめて並べ替え | [D.py](ABC127/D.py) |
| [ABC127 E](ABC127/E.md) | Cell Distance | 寄与を数える | [E.py](ABC127/E.py) |
| [ABC127 F](ABC127/F.md) | Absolute Minima | 中央値を保つ2つのヒープ | [F.py](ABC127/F.py) |
| [ABC128 C](ABC128/C.md) | Switches | bit全探索 | [C.py](ABC128/C.py) |
| [ABC128 D](ABC128/D.md) | equeue | 左右から取る個数を全部試す | [D.py](ABC128/D.py) |
| [ABC128 E](ABC128/E.md) | Roadwork | 近い順に決める | [E.py](ABC128/E.py) |
| [ABC128 F](ABC128/F.md) | Frog Jump | 差に注目した全探索 | [F.py](ABC128/F.py) |
| [ABC129 C](ABC129/C.md) | Typical Stairs | 階段のDP | [C.py](ABC129/C.py) |
| [ABC129 D](ABC129/D.md) | Lamp | 4方向の累積 | [D.py](ABC129/D.py) |
| [ABC129 E](ABC129/E.md) | Sum Equals Xor | 桁DP | [E.py](ABC129/E.py) |
| [ABC129 F](ABC129/F.md) | Takahashi's Basics in Education and Learning | 行列のべき乗 | [F.py](ABC129/F.py) |
| [ABC130 C](ABC130/C.md) | Rectangle Cutting | 長方形の中心 | [C.py](ABC130/C.py) |
| [ABC130 D](ABC130/D.md) | Enough Array | しゃくとり法 | [D.py](ABC130/D.py) |
| [ABC130 E](ABC130/E.md) | Common Subsequence | 二次元DP | [E.py](ABC130/E.py) |
| [ABC130 F](ABC130/F.md) | Minimum Bounding Box | 候補の時刻だけ調べる | [F.py](ABC130/F.py) |

## ABC131～140

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC131 C](ABC131/C.md) | Anti-Division | 包除原理 | [C.py](ABC131/C.py) |
| [ABC131 D](ABC131/D.md) | Megalomania | 〆切の早い順 | [D.py](ABC131/D.py) |
| [ABC131 E](ABC131/E.md) | Friendships | 星の形から辺を足す | [E.py](ABC131/E.py) |
| [ABC131 F](ABC131/F.md) | Must Be Rectangular! | x と y をつなぐ | [F.py](ABC131/F.py) |
| [ABC132 C](ABC132/C.md) | Divide the Problems | 真ん中の2つ | [C.py](ABC132/C.py) |
| [ABC132 D](ABC132/D.md) | Blue and Red Balls | 仕切りの考え方 | [D.py](ABC132/D.py) |
| [ABC132 E](ABC132/E.md) | Hopscotch Addict | 状態を増やしたBFS | [E.py](ABC132/E.py) |
| [ABC132 F](ABC132/F.md) | Small Products | 商が同じものをまとめるDP | [F.py](ABC132/F.py) |
| [ABC133 C](ABC133/C.md) | Remainder Minimization 2019 | 余りの周期 | [C.py](ABC133/C.py) |
| [ABC133 D](ABC133/D.md) | Rain Flows into Dams | 足し引きで1つを求める | [D.py](ABC133/D.py) |
| [ABC133 E](ABC133/E.md) | Virus Tree 2 | 根から順に塗る | [E.py](ABC133/E.py) |
| [ABC133 F](ABC133/F.md) | Colorful Tree | 根からの距離に分けて、まとめて答える | [F.py](ABC133/F.py) |
| [ABC134 C](ABC134/C.md) | Exception Handling | 1番目と2番目 | [C.py](ABC134/C.py) |
| [ABC134 D](ABC134/D.md) | Preparing Boxes | 大きい方から決める | [D.py](ABC134/D.py) |
| [ABC134 E](ABC134/E.md) | Sequence Decomposing | 貪欲法 + 二分探索 | [E.py](ABC134/E.py) |
| [ABC134 F](ABC134/F.md) | Permutation Oddness | 箱を後から決めるDP | [F.py](ABC134/F.py) |
| [ABC135 C](ABC135/C.md) | City Savers | 貪欲法 | [C.py](ABC135/C.py) |
| [ABC135 D](ABC135/D.md) | Digits Parade | 余りの桁DP | [D.py](ABC135/D.py) |
| [ABC135 E](ABC135/E.md) | Golf | 場合分けと対称性 | [E.py](ABC135/E.py) |
| [ABC135 F](ABC135/F.md) | Strings of Eternity | KMP法 + 輪の上の最長 | [F.py](ABC135/F.py) |
| [ABC136 C](ABC136/C.md) | Build Stairs | 貪欲法 | [C.py](ABC136/C.py) |
| [ABC136 D](ABC136/D.md) | Gathering Children | R と L の境目 | [D.py](ABC136/D.py) |
| [ABC136 E](ABC136/E.md) | Max GCD | 約数を全部試す | [E.py](ABC136/E.py) |
| [ABC136 F](ABC136/F.md) | Enclosed Points | 含まれない場合を引く | [F.py](ABC136/F.py) |
| [ABC137 C](ABC137/C.md) | Green Bin | 並べ替えてそろえる | [C.py](ABC137/C.py) |
| [ABC137 D](ABC137/D.md) | Summer Vacation | 後ろの日から考える | [D.py](ABC137/D.py) |
| [ABC137 E](ABC137/E.md) | Coins Respawn | ベルマン・フォード法 | [E.py](ABC137/E.py) |
| [ABC137 F](ABC137/F.md) | Polynomial Construction | フェルマーの小定理 | [F.py](ABC137/F.py) |
| [ABC138 C](ABC138/C.md) | Alchemist | 小さい順に合成 | [C.py](ABC138/C.py) |
| [ABC138 D](ABC138/D.md) | Ki | 木の累積和 | [D.py](ABC138/D.py) |
| [ABC138 E](ABC138/E.md) | Strings of Impurity | 二分探索で次の文字を探す | [E.py](ABC138/E.py) |
| [ABC138 F](ABC138/F.md) | Coincidence | 2進数の条件に言い換える桁DP | [F.py](ABC138/F.py) |
| [ABC139 C](ABC139/C.md) | Lower | 連続の長さ | [C.py](ABC139/C.py) |
| [ABC139 D](ABC139/D.md) | ModSum | 余りの最大 | [D.py](ABC139/D.py) |
| [ABC139 E](ABC139/E.md) | League | 変わった所だけ調べるシミュレーション | [E.py](ABC139/E.py) |
| [ABC139 F](ABC139/F.md) | Engines | 角度順の区間 | [F.py](ABC139/F.py) |
| [ABC140 C](ABC140/C.md) | Maximal Value | 両方の条件の小さい方 | [C.py](ABC140/C.py) |
| [ABC140 D](ABC140/D.md) | Face Produces Unhappiness | 境目を減らす | [D.py](ABC140/D.py) |
| [ABC140 E](ABC140/E.md) | Second Sum | 大小の順に消す連結リスト | [E.py](ABC140/E.py) |
| [ABC140 F](ABC140/F.md) | Many Slimes | 大きい順の貪欲法 | [F.py](ABC140/F.py) |

## ABC141～150

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC141 C](ABC141/C.md) | Attack Survival | 正解数を数える | [C.py](ABC141/C.py) |
| [ABC141 D](ABC141/D.md) | Powerful Discount Tickets | 優先度付きキュー | [D.py](ABC141/D.py) |
| [ABC141 E](ABC141/E.md) | Who Says a Pun? | 長さで二分探索 | [E.py](ABC141/E.py) |
| [ABC141 F](ABC141/F.md) | Xor Sum 3 | XORの基底 | [F.py](ABC141/F.py) |
| [ABC142 C](ABC142/C.md) | Go to School | 逆に並べる | [C.py](ABC142/C.py) |
| [ABC142 D](ABC142/D.md) | Disjoint Set of Common Divisors | 素因数の種類 | [D.py](ABC142/D.py) |
| [ABC142 E](ABC142/E.md) | Get Everything | ビットDP | [E.py](ABC142/E.py) |
| [ABC142 F](ABC142/F.md) | Pure | 最も短い閉路 | [F.py](ABC142/F.py) |
| [ABC143 C](ABC143/C.md) | Slimes | 隣との違いを数える | [C.py](ABC143/C.py) |
| [ABC143 D](ABC143/D.md) | Triangles | 2つの位置を動かす | [D.py](ABC143/D.py) |
| [ABC143 E](ABC143/E.md) | Travel by Car | ワーシャル・フロイド法を2回 | [E.py](ABC143/E.py) |
| [ABC143 F](ABC143/F.md) | Distinct Numbers | 逆に考える | [F.py](ABC143/F.py) |
| [ABC144 C](ABC144/C.md) | Walk on Multiplication Table | 約数の組 | [C.py](ABC144/C.py) |
| [ABC144 D](ABC144/D.md) | Water Bottle | 図形と三角関数 | [D.py](ABC144/D.py) |
| [ABC144 E](ABC144/E.md) | Gluttony | 答えで二分探索 | [E.py](ABC144/E.py) |
| [ABC144 F](ABC144/F.md) | Fork in the Road | 期待値と、訪れる確率 | [F.py](ABC144/F.py) |
| [ABC145 C](ABC145/C.md) | Average Length | 平均は「ペアごと」に考える | [C.py](ABC145/C.py) |
| [ABC145 D](ABC145/D.md) | Knight | 移動の種類ごとの回数 | [D.py](ABC145/D.py) |
| [ABC145 E](ABC145/E.md) | All-you-can-eat | 最後の1つを特別扱いするナップサック | [E.py](ABC145/E.py) |
| [ABC145 F](ABC145/F.md) | Laminate | 取り除く列を選ぶDP | [F.py](ABC145/F.py) |
| [ABC146 C](ABC146/C.md) | Buy an Integer | 値段で二分探索 | [C.py](ABC146/C.py) |
| [ABC146 D](ABC146/D.md) | Coloring Edges on Tree | 木の辺の塗り分け | [D.py](ABC146/D.py) |
| [ABC146 E](ABC146/E.md) | Rem of Sum is Num | 式を変形して辞書で数える | [E.py](ABC146/E.py) |
| [ABC146 F](ABC146/F.md) | Sugoroku | ゴールから逆に進む | [F.py](ABC146/F.py) |
| [ABC147 C](ABC147/C.md) | HonestOrUnkind2 | bit全探索で証言を確かめる | [C.py](ABC147/C.py) |
| [ABC147 D](ABC147/D.md) | Xor Sum 4 | 桁ごとに考える | [D.py](ABC147/D.py) |
| [ABC147 E](ABC147/E.md) | Balanced Path | ビットセットのDP | [E.py](ABC147/E.py) |
| [ABC147 F](ABC147/F.md) | Sum Difference | 区間の和集合 | [F.py](ABC147/F.py) |
| [ABC148 C](ABC148/C.md) | Snack | 最小公倍数 | [C.py](ABC148/C.py) |
| [ABC148 D](ABC148/D.md) | Brick Break | 順番に探す | [D.py](ABC148/D.py) |
| [ABC148 E](ABC148/E.md) | Double Factorial | 5の個数を数える | [E.py](ABC148/E.py) |
| [ABC148 F](ABC148/F.md) | Playing Tag on Tree | 逃げ切れる一番遠い場所 | [F.py](ABC148/F.py) |
| [ABC149 C](ABC149/C.md) | Next Prime | 素数を順に試す | [C.py](ABC149/C.py) |
| [ABC149 D](ABC149/D.md) | Prediction and Restriction | K 個おきに分ける | [D.py](ABC149/D.py) |
| [ABC149 E](ABC149/E.md) | Handshake | 上から M 番目を二分探索 | [E.py](ABC149/E.py) |
| [ABC149 F](ABC149/F.md) | Surrounded Nodes | 期待値を辺に分ける | [F.py](ABC149/F.py) |
| [ABC150 C](ABC150/C.md) | Count Order | 順列を全部並べる | [C.py](ABC150/C.py) |
| [ABC150 D](ABC150/D.md) | Semi Common Multiple | 半分にして最小公倍数 | [D.py](ABC150/D.py) |
| [ABC150 E](ABC150/E.md) | Change a Little Bit | 1つずつの貢献を数える | [E.py](ABC150/E.py) |
| [ABC150 F](ABC150/F.md) | Xor Shift | 隣同士のXORで比べる | [F.py](ABC150/F.py) |

## ABC151～160

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC151 C](ABC151/C.md) | Welcome to AtCoder | 問題ごとに状態を持つ | [C.py](ABC151/C.py) |
| [ABC151 D](ABC151/D.md) | Maze Master | 全部のマスからBFS | [D.py](ABC151/D.py) |
| [ABC151 E](ABC151/E.md) | Max-Min Sums | 最大になる回数を数える | [E.py](ABC151/E.py) |
| [ABC151 F](ABC151/F.md) | Enclose All | 候補の中心を全部試す | [F.py](ABC151/F.py) |
| [ABC152 C](ABC152/C.md) | Low Elements | 今までの最小 | [C.py](ABC152/C.py) |
| [ABC152 D](ABC152/D.md) | Handstand 2 | 先頭と末尾で分類 | [D.py](ABC152/D.py) |
| [ABC152 E](ABC152/E.md) | Flatten | 最小公倍数と逆元 | [E.py](ABC152/E.py) |
| [ABC152 F](ABC152/F.md) | Tree and Constraints | 包除原理 + ビット | [F.py](ABC152/F.py) |
| [ABC153 C](ABC153/C.md) | Fennec vs Monster | 大きいものに必殺技 | [C.py](ABC153/C.py) |
| [ABC153 D](ABC153/D.md) | Caracal vs Monster | 半分になる回数 | [D.py](ABC153/D.py) |
| [ABC153 E](ABC153/E.md) | Crested Ibis vs Monster | 個数制限のないナップサック | [E.py](ABC153/E.py) |
| [ABC153 F](ABC153/F.md) | Silver Fox vs Monster | 左から順に倒す | [F.py](ABC153/F.py) |
| [ABC154 C](ABC154/C.md) | Distinct or Not | 集合の大きさ | [C.py](ABC154/C.py) |
| [ABC154 D](ABC154/D.md) | Dice in Line | 期待値の合計とスライド | [D.py](ABC154/D.py) |
| [ABC154 E](ABC154/E.md) | Almost Everywhere Zero | 0でない数字を数える桁DP | [E.py](ABC154/E.py) |
| [ABC154 F](ABC154/F.md) | Many Many Paths | 経路の数の公式 | [F.py](ABC154/F.py) |
| [ABC155 C](ABC155/C.md) | Poll | 一番多いものを全部 | [C.py](ABC155/C.py) |
| [ABC155 D](ABC155/D.md) | Pairs | K 番目を二分探索 | [D.py](ABC155/D.py) |
| [ABC155 E](ABC155/E.md) | Payment | 繰り上がりを状態にするDP | [E.py](ABC155/E.py) |
| [ABC155 F](ABC155/F.md) | Perils in Parallel | 差をとってグラフにする | [F.py](ABC155/F.py) |
| [ABC156 C](ABC156/C.md) | Rally | 全部の場所を試す | [C.py](ABC156/C.py) |
| [ABC156 D](ABC156/D.md) | Bouquet | 大きな n の組み合わせ | [D.py](ABC156/D.py) |
| [ABC156 E](ABC156/E.md) | Roaming | 0人の部屋の数で場合分け | [E.py](ABC156/E.py) |
| [ABC156 F](ABC156/F.md) | Modularness | 余りが戻る回数を数える | [F.py](ABC156/F.py) |
| [ABC157 C](ABC157/C.md) | Guess The Number | 全部試す | [C.py](ABC157/C.py) |
| [ABC157 D](ABC157/D.md) | Friend Suggestions | グループの人数から引く | [D.py](ABC157/D.py) |
| [ABC157 E](ABC157/E.md) | Simple String Queries | 文字の種類を持つセグメント木 | [E.py](ABC157/E.py) |
| [ABC157 F](ABC157/F.md) | Yakiniku Optimization Problem | 時間で二分探索 + 円の交点 | [F.py](ABC157/F.py) |
| [ABC158 C](ABC158/C.md) | Tax Increase | 価格を全部試す | [C.py](ABC158/C.py) |
| [ABC158 D](ABC158/D.md) | String Formation | 反転したことを覚えておく | [D.py](ABC158/D.py) |
| [ABC158 E](ABC158/E.md) | Divisible Substring | 後ろからの余り | [E.py](ABC158/E.py) |
| [ABC158 F](ABC158/F.md) | Removing Robots | 右から決めるDP | [F.py](ABC158/F.py) |
| [ABC159 C](ABC159/C.md) | Maximum Volume | 立方体が最大 | [C.py](ABC159/C.py) |
| [ABC159 D](ABC159/D.md) | Banned K | 1つ除いた影響だけ計算する | [D.py](ABC159/D.py) |
| [ABC159 E](ABC159/E.md) | Dividing Chocolate | 横の切り方を全部試す | [E.py](ABC159/E.py) |
| [ABC159 F](ABC159/F.md) | Knapsack for All Segments | 左端の選び方をかけるDP | [F.py](ABC159/F.py) |
| [ABC160 C](ABC160/C.md) | Traveling Salesman around Lake | 一番長いすき間を避ける | [C.py](ABC160/C.py) |
| [ABC160 D](ABC160/D.md) | Line++ | 近道を使うか使わないか | [D.py](ABC160/D.py) |
| [ABC160 E](ABC160/E.md) | Red and Green Apples | 必要な分だけ候補にする | [E.py](ABC160/E.py) |
| [ABC160 F](ABC160/F.md) | Distributing Integers | 全部の頂点を根にする（全方位木DP） | [F.py](ABC160/F.py) |

## ABC161～170

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC161 C](ABC161/C.md) | Replacing Integer | 余りと反対側 | [C.py](ABC161/C.py) |
| [ABC161 D](ABC161/D.md) | Lunlun Number | 小さい順に作る | [D.py](ABC161/D.py) |
| [ABC161 E](ABC161/E.md) | Yutori | 早い予定と遅い予定をくらべる | [E.py](ABC161/E.py) |
| [ABC161 F](ABC161/F.md) | Division or Subtraction | 約数で場合分け | [F.py](ABC161/F.py) |
| [ABC162 C](ABC162/C.md) | Sum of gcd of Tuples (Easy) | 3重ループ | [C.py](ABC162/C.py) |
| [ABC162 D](ABC162/D.md) | RGB Triplets | 全部から、だめなものを引く | [D.py](ABC162/D.py) |
| [ABC162 E](ABC162/E.md) | Sum of gcd of Tuples (Hard) | 大きい公約数から決める | [E.py](ABC162/E.py) |
| [ABC162 F](ABC162/F.md) | Select Half | 休みの余裕が少ないDP | [F.py](ABC162/F.py) |
| [ABC163 C](ABC163/C.md) | management | 回数を数える | [C.py](ABC163/C.py) |
| [ABC163 D](ABC163/D.md) | Sum of Large Numbers | 最小から最大まで全部できる | [D.py](ABC163/D.py) |
| [ABC163 E](ABC163/E.md) | Active Infants | 大きい順に端へ置くDP | [E.py](ABC163/E.py) |
| [ABC163 F](ABC163/F.md) | path pass i | その色を消したときのかたまり | [F.py](ABC163/F.py) |
| [ABC164 C](ABC164/C.md) | gacha | 種類を数える | [C.py](ABC164/C.py) |
| [ABC164 D](ABC164/D.md) | Multiple of 2019 | 後ろからの余り | [D.py](ABC164/D.py) |
| [ABC164 E](ABC164/E.md) | Two Currencies | 銀貨の枚数を状態にする | [E.py](ABC164/E.py) |
| [ABC164 F](ABC164/F.md) | I hate Matrix Construction | 桁ごとに行列を作る | [F.py](ABC164/F.py) |
| [ABC165 C](ABC165/C.md) | Many Requirements | 全部の数列を試す | [C.py](ABC165/C.py) |
| [ABC165 D](ABC165/D.md) | Floor Function | 式を簡単にする | [D.py](ABC165/D.py) |
| [ABC165 E](ABC165/E.md) | Rotation Matching | 差が全部違う組を作る | [E.py](ABC165/E.py) |
| [ABC165 F](ABC165/F.md) | LIS on Tree | 木の上のLIS（元に戻す） | [F.py](ABC165/F.py) |
| [ABC166 C](ABC166/C.md) | Peaks | 隣と全部くらべる | [C.py](ABC166/C.py) |
| [ABC166 D](ABC166/D.md) | I hate Factorization | 小さい範囲を全部試す | [D.py](ABC166/D.py) |
| [ABC166 E](ABC166/E.md) | This Message Will Self-Destruct in 5s | 式を左右に分ける | [E.py](ABC166/E.py) |
| [ABC166 F](ABC166/F.md) | Three Variables Game | 1つ先まで見る | [F.py](ABC166/F.py) |
| [ABC167 C](ABC167/C.md) | Skill Up | 買う本を全部試す | [C.py](ABC167/C.py) |
| [ABC167 D](ABC167/D.md) | Teleporter | 周期を見つける | [D.py](ABC167/D.py) |
| [ABC167 E](ABC167/E.md) | Colorful Blocks | 同じ色の境目の数で分ける | [E.py](ABC167/E.py) |
| [ABC167 F](ABC167/F.md) | Bracket Sequencing | 高さで並べ替える | [F.py](ABC167/F.py) |
| [ABC168 C](ABC168/C.md) | : (Colon) | 針の先の座標 | [C.py](ABC168/C.py) |
| [ABC168 D](ABC168/D.md) | .. (Double Dots) | BFSで来た方向を記録 | [D.py](ABC168/D.py) |
| [ABC168 E](ABC168/E.md) | ∙ (Bullet) | 傾きで分類する | [E.py](ABC168/E.py) |
| [ABC168 F](ABC168/F.md) | . (Single Dot) | 座標圧縮 + BFS | [F.py](ABC168/F.py) |
| [ABC169 C](ABC169/C.md) | Multiplication 3 | 整数に直して計算 | [C.py](ABC169/C.py) |
| [ABC169 D](ABC169/D.md) | Div Game | 素因数の個数を小さい順に使う | [D.py](ABC169/D.py) |
| [ABC169 E](ABC169/E.md) | Count Median | 最小と最大の間は全部できる | [E.py](ABC169/E.py) |
| [ABC169 F](ABC169/F.md) | Knapsack for All Subsets | 3通りの選び方のDP | [F.py](ABC169/F.py) |
| [ABC170 C](ABC170/C.md) | Forbidden List | 近い順に調べる | [C.py](ABC170/C.py) |
| [ABC170 D](ABC170/D.md) | Not Divisible | 倍数に印を付ける | [D.py](ABC170/D.py) |
| [ABC170 E](ABC170/E.md) | Smart Infants | 削除を後回しにするヒープ | [E.py](ABC170/E.py) |
| [ABC170 F](ABC170/F.md) | Pond Skater | 途中で止まるBFS | [F.py](ABC170/F.py) |

## ABC171～180

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC171 C](ABC171/C.md) | One Quadrillion and One Dalmatians | 26進数のようなもの | [C.py](ABC171/C.py) |
| [ABC171 D](ABC171/D.md) | Replacing | 個数で管理する | [D.py](ABC171/D.py) |
| [ABC171 E](ABC171/E.md) | Red Scarf | XORの打ち消し | [E.py](ABC171/E.py) |
| [ABC171 F](ABC171/F.md) | Strivore | 文字の中身は関係ない | [F.py](ABC171/F.py) |
| [ABC172 C](ABC172/C.md) | Tsundoku | 片方の冊数を決める | [C.py](ABC172/C.py) |
| [ABC172 D](ABC172/D.md) | Sum of Divisors | 足す順番を入れ替える | [D.py](ABC172/D.py) |
| [ABC172 E](ABC172/E.md) | NEQ | 包除原理 | [E.py](ABC172/E.py) |
| [ABC172 F](ABC172/F.md) | Unfair Nim | 和とXORから2つの数を作る | [F.py](ABC172/F.py) |
| [ABC173 D](ABC173/D.md) | Chat in a Circle | 貪欲法 | [D.py](ABC173/D.py) |
| [ABC174 D](ABC174/D.md) | Alter Altar | 最終形から考える | [D.py](ABC174/D.py) |
| [ABC175 D](ABC175/D.md) | Moving Piece | ループ（周期）を利用する | [D.py](ABC175/D.py) |
| [ABC176 D](ABC176/D.md) | Wizard in Maze | 0-1 BFS | [D.py](ABC176/D.py) |
| [ABC177 D](ABC177/D.md) | Friends | Union-Find | [D.py](ABC177/D.py) |
| [ABC178 D](ABC178/D.md) | Redistribution | DP + 累積和 | [D.py](ABC178/D.py) |
| [ABC179 D](ABC179/D.md) | Leaping Tak | DP + 累積和 | [D.py](ABC179/D.py) |
| [ABC179 E](ABC179/E.md) | Sequence Sum | ループ（周期）を見つける | [E.py](ABC179/E.py) |
