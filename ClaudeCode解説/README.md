# Claude Code による解説

AtCoder の問題を Claude Code が解き、考え方から順に説明したものです。
自分で少し考えてから読むのがおすすめです。

ABC001～490 の全問題（ABC316 は欠番）を扱います。現在 3068 問です。

- 解答は Python です。計算量の多い問題は PyPy での提出をおすすめします。各解説に注意を書いています。
- 問題ページのサンプルで確認しています。AtCoder への提出はしていないので、ジャッジの結果（AC）は未確認です。

**勉強したい技術から問題を選ぶとき**：[アルゴリズム別の問題まとめ](./アルゴリズム別/README.md) ／ [DP の学習コース](./アルゴリズム別/DPの学習コース.md)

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
| [ABC006 A](ABC006/A.md) | 世界のFizzBuzz | 余り | [A.py](ABC006/A.py) |
| [ABC006 B](ABC006/B.md) | トリボナッチ数列 | 直前の3つだけを持って進める | [B.py](ABC006/B.py) |
| [ABC006 C](ABC006/C.md) | スフィンクスのなぞなぞ | 式で考える | [C.py](ABC006/C.py) |
| [ABC006 D](ABC006/D.md) | トランプ挿入ソート | 最長増加部分列（LIS） | [D.py](ABC006/D.py) |
| [ABC007 A](ABC007/A.md) | 植木算 | 植木算 | [A.py](ABC007/A.py) |
| [ABC007 B](ABC007/B.md) | 辞書式順序 | 一番小さい文字列と比べる | [B.py](ABC007/B.py) |
| [ABC007 C](ABC007/C.md) | 幅優先探索 | 幅優先探索（BFS） | [C.py](ABC007/C.py) |
| [ABC007 D](ABC007/D.md) | 禁止された数字 | 桁DPの考え方 | [D.py](ABC007/D.py) |
| [ABC008 A](ABC008/A.md) | アルバム | 両はしを含む個数 | [A.py](ABC008/A.py) |
| [ABC008 B](ABC008/B.md) | 投票 | 辞書で数える | [B.py](ABC008/B.py) |
| [ABC008 C](ABC008/C.md) | コイン | 期待値の線形性 | [C.py](ABC008/C.py) |
| [ABC008 D](ABC008/D.md) | 金塊ゲーム | メモ化再帰 | [D.py](ABC008/D.py) |
| [ABC009 A](ABC009/A.md) | 引越し作業 | 切り上げの割り算 | [A.py](ABC009/A.py) |
| [ABC009 B](ABC009/B.md) | 心配性な富豪、ファミリーレストランに行く。 | 同じ値を1つにまとめて並べる | [B.py](ABC009/B.py) |
| [ABC009 C](ABC009/C.md) | 辞書式順序ふたたび | 貪欲法 | [C.py](ABC009/C.py) |
| [ABC009 D](ABC009/D.md) | 漸化式 | 行列累乗 | [D.py](ABC009/D.py) |
| [ABC010 A](ABC010/A.md) | ハンドルネーム | 文字列をつなげる | [A.py](ABC010/A.py) |
| [ABC010 B](ABC010/B.md) | 花占い | だめな枚数の間、1枚ずつ減らす | [B.py](ABC010/B.py) |
| [ABC010 C](ABC010/C.md) | 浮気調査 | 距離の計算 | [C.py](ABC010/C.py) |
| [ABC010 D](ABC010/D.md) | 浮気予防 | 最大流・最小カット | [D.py](ABC010/D.py) |

## ABC011～020

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC011 A](ABC011/A.md) | 来月は何月？ | 12 の次は 1 | [A.py](ABC011/A.py) |
| [ABC011 B](ABC011/B.md) | 名前の確認 | 大文字と小文字の変換 | [B.py](ABC011/B.py) |
| [ABC011 C](ABC011/C.md) | 123引き算 | DP | [C.py](ABC011/C.py) |
| [ABC011 D](ABC011/D.md) | 大ジャンプ | 組み合わせと確率 | [D.py](ABC011/D.py) |
| [ABC012 A](ABC012/A.md) | スワップ | 入れかえて出力 | [A.py](ABC012/A.py) |
| [ABC012 B](ABC012/B.md) | 入浴時間 | 秒を時・分・秒に分ける | [B.py](ABC012/B.py) |
| [ABC012 C](ABC012/C.md) | 九九足し算 | 全探索 | [C.py](ABC012/C.py) |
| [ABC012 D](ABC012/D.md) | バスと避けられない運命 | ワーシャル・フロイド法 | [D.py](ABC012/D.py) |
| [ABC013 A](ABC013/A.md) | A | 文字列の中の場所 | [A.py](ABC013/A.py) |
| [ABC013 B](ABC013/B.md) | 錠 | 右回りと左回りの短い方 | [B.py](ABC013/B.py) |
| [ABC013 C](ABC013/C.md) | 節制 | 片方を決め打ち | [C.py](ABC013/C.py) |
| [ABC013 D](ABC013/D.md) | 阿弥陀 | 周期（巡回） | [D.py](ABC013/D.py) |
| [ABC014 A](ABC014/A.md) | けんしょう先生のお菓子配り | 足りない分は余りから | [A.py](ABC014/A.py) |
| [ABC014 B](ABC014/B.md) | 価格の合計 | ビットが立っているか調べる | [B.py](ABC014/B.py) |
| [ABC014 C](ABC014/C.md) | AtColor | いもす法 | [C.py](ABC014/C.py) |
| [ABC014 D](ABC014/D.md) | 閉路 | 最小共通祖先（LCA） | [D.py](ABC014/D.py) |
| [ABC015 A](ABC015/A.md) | 高橋くんの研修 | 長さをくらべる | [A.py](ABC015/A.py) |
| [ABC015 B](ABC015/B.md) | 高橋くんの集計 | 0 をのぞいた平均を切り上げる | [B.py](ABC015/B.py) |
| [ABC015 C](ABC015/C.md) | 高橋くんのバグ探し | 全探索 | [C.py](ABC015/C.py) |
| [ABC015 D](ABC015/D.md) | 高橋くんの苦悩 | ナップサックDP | [D.py](ABC015/D.py) |
| [ABC016 A](ABC016/A.md) | 12月6日 | 余りが 0 か | [A.py](ABC016/A.py) |
| [ABC016 B](ABC016/B.md) | A±B Problem | 2つの条件の組み合わせ | [B.py](ABC016/B.py) |
| [ABC016 C](ABC016/C.md) | 友達の友達 | グラフ・集合 | [C.py](ABC016/C.py) |
| [ABC016 D](ABC016/D.md) | 一刀両断 | 線分の交差判定 | [D.py](ABC016/D.py) |
| [ABC017 A](ABC017/A.md) | プロコン | 割合を計算して足す | [A.py](ABC017/A.py) |
| [ABC017 B](ABC017/B.md) | choku語 | 部品を取り除いて残りを見る | [B.py](ABC017/B.py) |
| [ABC017 C](ABC017/C.md) | ハイスコア | いもす法・逆から考える | [C.py](ABC017/C.py) |
| [ABC017 D](ABC017/D.md) | サプリメント | DP + しゃくとり法 | [D.py](ABC017/D.py) |
| [ABC018 A](ABC018/A.md) | 豆まき | 自分より大きい人を数える | [A.py](ABC018/A.py) |
| [ABC018 B](ABC018/B.md) | 文字列の反転 | 文字列の一部を逆にする | [B.py](ABC018/B.py) |
| [ABC018 C](ABC018/C.md) | 菱型カウント | 多始点BFS | [C.py](ABC018/C.py) |
| [ABC018 D](ABC018/D.md) | バレンタインデー | 全探索 + 貪欲法 | [D.py](ABC018/D.py) |
| [ABC019 A](ABC019/A.md) | 高橋くんと年齢 | 並べて真ん中 | [A.py](ABC019/A.py) |
| [ABC019 B](ABC019/B.md) | 高橋くんと文字列圧縮 | 同じ文字のかたまりに分ける | [B.py](ABC019/B.py) |
| [ABC019 C](ABC019/C.md) | 高橋くんと魔法の箱 | 代表の形にそろえる | [C.py](ABC019/C.py) |
| [ABC019 D](ABC019/D.md) | 高橋くんと木の直径 | 木の直径（インタラクティブ） | [D.py](ABC019/D.py) |
| [ABC020 A](ABC020/A.md) | クイズ | 条件分岐 | [A.py](ABC020/A.py) |
| [ABC020 B](ABC020/B.md) | 足し算 | 文字列としてつなげる | [B.py](ABC020/B.py) |
| [ABC020 C](ABC020/C.md) | 壁抜け | 二分探索 + ダイクストラ法 | [C.py](ABC020/C.py) |
| [ABC020 D](ABC020/D.md) | LCM Rush | 約数と包除原理 | [D.py](ABC020/D.py) |

## ABC021～030

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC021 A](ABC021/A.md) | 足し算 | 1 だけを使う | [A.py](ABC021/A.py) |
| [ABC021 B](ABC021/B.md) | 嘘つきの高橋くん | 同じ町を2回通ったら最短ではない | [B.py](ABC021/B.py) |
| [ABC021 C](ABC021/C.md) | 正直者の高橋くん | BFS で最短経路の数え上げ | [C.py](ABC021/C.py) |
| [ABC021 D](ABC021/D.md) | 多重ループ | 重複組み合わせ | [D.py](ABC021/D.py) |
| [ABC022 A](ABC022/A.md) | Best Body | 毎日の体重を計算して数える | [A.py](ABC022/A.py) |
| [ABC022 B](ABC022/B.md) | Bumble Bee | 前に出てきたか | [B.py](ABC022/B.py) |
| [ABC022 C](ABC022/C.md) | Blue Bird | ワーシャル・フロイド法 | [C.py](ABC022/C.py) |
| [ABC022 D](ABC022/D.md) | Big Bang | 重心を使う | [D.py](ABC022/D.py) |
| [ABC023 A](ABC023/A.md) | 加算王 | 各桁の和 | [A.py](ABC023/A.py) |
| [ABC023 B](ABC023/B.md) | 手芸王 | 手順の通りに作ってくらべる | [B.py](ABC023/B.py) |
| [ABC023 C](ABC023/C.md) | 収集王 | 数え上げ | [C.py](ABC023/C.py) |
| [ABC023 D](ABC023/D.md) | 射撃王 | 二分探索 + 貪欲法 | [D.py](ABC023/D.py) |
| [ABC024 A](ABC024/A.md) | 動物園 | 団体の割引 | [A.py](ABC024/A.py) |
| [ABC024 B](ABC024/B.md) | 自動ドア | 開いている間に次の人が来るか | [B.py](ABC024/B.py) |
| [ABC024 C](ABC024/C.md) | 民族大移動 | 区間を広げる | [C.py](ABC024/C.py) |
| [ABC024 D](ABC024/D.md) | 動的計画法 | 式変形と逆元 | [D.py](ABC024/D.py) |
| [ABC025 A](ABC025/A.md) | 25個の文字列 | 2文字の組を番号で求める | [A.py](ABC025/A.py) |
| [ABC025 B](ABC025/B.md) | 双子とスイカ割り | 東をプラス、西をマイナスにする | [B.py](ABC025/B.py) |
| [ABC025 C](ABC025/C.md) | 双子と○×ゲーム | ゲーム木の探索（ミニマックス） | [C.py](ABC025/C.py) |
| [ABC025 D](ABC025/D.md) | 25個の整数 | bitDP | [D.py](ABC025/D.py) |
| [ABC026 A](ABC026/A.md) | 掛け算の最大値 | 半分ずつが最大 | [A.py](ABC026/A.py) |
| [ABC026 B](ABC026/B.md) | N重丸 | 大きい順に足す・引くをくり返す | [B.py](ABC026/B.py) |
| [ABC026 C](ABC026/C.md) | 高橋君の給料 | 木の再帰 | [C.py](ABC026/C.py) |
| [ABC026 D](ABC026/D.md) | 高橋君ボール1号 | 二分探索（実数） | [D.py](ABC026/D.py) |
| [ABC027 A](ABC027/A.md) | 長方形 | 1つだけ違うもの | [A.py](ABC027/A.py) |
| [ABC027 B](ABC027/B.md) | 島と橋 | 左側だけで足りているか | [B.py](ABC027/B.py) |
| [ABC027 C](ABC027/C.md) | 倍々ゲーム | ゲームの必勝法 | [C.py](ABC027/C.py) |
| [ABC027 D](ABC027/D.md) | ロボット | 貪欲法 | [D.py](ABC027/D.py) |
| [ABC028 A](ABC028/A.md) | テスト評価 | 範囲で分ける | [A.py](ABC028/A.py) |
| [ABC028 B](ABC028/B.md) | 文字数カウント | 文字ごとに count | [B.py](ABC028/B.py) |
| [ABC028 C](ABC028/C.md) | 数を3つ選ぶマン | 全探索 | [C.py](ABC028/C.py) |
| [ABC028 D](ABC028/D.md) | 乱数生成 | 確率の場合分け | [D.py](ABC028/D.py) |
| [ABC029 A](ABC029/A.md) | 複数形 | 文字列をつなげる | [A.py](ABC029/A.py) |
| [ABC029 B](ABC029/B.md) | カキ | 文字が含まれるか | [B.py](ABC029/B.py) |
| [ABC029 C](ABC029/C.md) | Brute-force Attack | 全列挙 | [C.py](ABC029/C.py) |
| [ABC029 D](ABC029/D.md) | 1 | 桁ごとに数える | [D.py](ABC029/D.py) |
| [ABC030 A](ABC030/A.md) | 勝率計算 | 分数をかけ算でくらべる | [A.py](ABC030/A.py) |
| [ABC030 B](ABC030/B.md) | 時計盤 | 針の角度を計算する | [B.py](ABC030/B.py) |
| [ABC030 C](ABC030/C.md) | 飛行機乗り | 貪欲法 | [C.py](ABC030/C.py) |
| [ABC030 D](ABC030/D.md) | へんてこ辞書 | ループの利用 | [D.py](ABC030/D.py) |

## ABC031～040

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC031 A](ABC031/A.md) | ゲーム | 小さい方を増やす | [A.py](ABC031/A.py) |
| [ABC031 B](ABC031/B.md) | 運動管理 | 3つの場合に分ける | [B.py](ABC031/B.py) |
| [ABC031 C](ABC031/C.md) | 数列ゲーム | 全探索 | [C.py](ABC031/C.py) |
| [ABC031 D](ABC031/D.md) | 語呂合わせ | 深さ優先探索 | [D.py](ABC031/D.py) |
| [ABC032 A](ABC032/A.md) | 高橋君と青木君の好きな数 | 条件に合うまで 1 ずつ増やす | [A.py](ABC032/A.py) |
| [ABC032 B](ABC032/B.md) | 高橋君とパスワード | 部分文字列を集合に入れる | [B.py](ABC032/B.py) |
| [ABC032 C](ABC032/C.md) | 列 | しゃくとり法 | [C.py](ABC032/C.py) |
| [ABC032 D](ABC032/D.md) | ナップサック問題 | ナップサック（3通りの解き方） | [D.py](ABC032/D.py) |
| [ABC033 A](ABC033/A.md) | 暗証番号 | 全部同じ文字か | [A.py](ABC033/A.py) |
| [ABC033 B](ABC033/B.md) | 町の合併 | 過半数の町を探す | [B.py](ABC033/B.py) |
| [ABC033 C](ABC033/C.md) | 数式の書き換え | 式の性質 | [C.py](ABC033/C.py) |
| [ABC033 D](ABC033/D.md) | 三角形の分類 | 角度のソート | [D.py](ABC033/D.py) |
| [ABC034 A](ABC034/A.md) | テスト | 大小をくらべる | [A.py](ABC034/A.py) |
| [ABC034 B](ABC034/B.md) | ペア | 奇数と偶数の組 | [B.py](ABC034/B.py) |
| [ABC034 C](ABC034/C.md) | 経路 | 組み合わせ | [C.py](ABC034/C.py) |
| [ABC034 D](ABC034/D.md) | 食塩水 | 平均の最大化（二分探索） | [D.py](ABC034/D.py) |
| [ABC035 A](ABC035/A.md) | テレビ | 比をかけ算でくらべる | [A.py](ABC035/A.py) |
| [ABC035 B](ABC035/B.md) | ドローン | ? は遠ざかるか近づくかだけ | [B.py](ABC035/B.py) |
| [ABC035 C](ABC035/C.md) | オセロ | いもす法 | [C.py](ABC035/C.py) |
| [ABC035 D](ABC035/D.md) | トレジャーハント | ダイクストラ法を2回 | [D.py](ABC035/D.py) |
| [ABC036 A](ABC036/A.md) | お茶 | 切り上げの割り算 | [A.py](ABC036/A.py) |
| [ABC036 B](ABC036/B.md) | 回転 | 下から読むと回転になる | [B.py](ABC036/B.py) |
| [ABC036 C](ABC036/C.md) | 座圧 | 座標圧縮 | [C.py](ABC036/C.py) |
| [ABC036 D](ABC036/D.md) | 塗り絵 | 木DP | [D.py](ABC036/D.py) |
| [ABC037 A](ABC037/A.md) | 饅頭 | 安い方だけを買う | [A.py](ABC037/A.py) |
| [ABC037 B](ABC037/B.md) | 編集 | 範囲をそのまま書きかえる | [B.py](ABC037/B.py) |
| [ABC037 C](ABC037/C.md) | 総和 | 累積和 | [C.py](ABC037/C.py) |
| [ABC037 D](ABC037/D.md) | 経路 | 順番を決めて DP | [D.py](ABC037/D.py) |
| [ABC038 A](ABC038/A.md) | お茶 | 最後の文字を見る | [A.py](ABC038/A.py) |
| [ABC038 B](ABC038/B.md) | ディスプレイ | 同じ長さの辺があるか | [B.py](ABC038/B.py) |
| [ABC038 C](ABC038/C.md) | 単調増加 | 連続する区間の数え上げ | [C.py](ABC038/C.py) |
| [ABC038 D](ABC038/D.md) | プレゼント | 並べ替え + LIS | [D.py](ABC038/D.py) |
| [ABC039 A](ABC039/A.md) | 高橋直体 | 3種類の面が2枚ずつ | [A.py](ABC039/A.py) |
| [ABC039 B](ABC039/B.md) | エージェント高橋君 | 小さい順に4乗を試す | [B.py](ABC039/B.py) |
| [ABC039 C](ABC039/C.md) | ピアニスト高橋君 | パターンの照合 | [C.py](ABC039/C.py) |
| [ABC039 D](ABC039/D.md) | 画像処理高橋君 | 逆向きに復元 | [D.py](ABC039/D.py) |
| [ABC040 A](ABC040/A.md) | 赤赤赤赤青 | 近い方のはし | [A.py](ABC040/A.py) |
| [ABC040 B](ABC040/B.md) | □□□□□ | 縦と横を全部試す | [B.py](ABC040/B.py) |
| [ABC040 C](ABC040/C.md) | 柱柱柱柱柱 | DP | [C.py](ABC040/C.py) |
| [ABC040 D](ABC040/D.md) | 道路の老朽化対策について | Union-Find + 質問の並べ替え | [D.py](ABC040/D.py) |

## ABC041～050

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC041 A](ABC041/A.md) | 添字 | i 文字目を取り出す | [A.py](ABC041/A.py) |
| [ABC041 B](ABC041/B.md) | 直方体 | 大きい数の余り | [B.py](ABC041/B.py) |
| [ABC041 C](ABC041/C.md) | 背の順 | 番号つきの並べ替え | [C.py](ABC041/C.py) |
| [ABC041 D](ABC041/D.md) | 徒競走 | bitDP | [D.py](ABC041/D.py) |
| [ABC042 A](ABC042/A.md) | 和風いろはちゃんイージー | 並べ替えてくらべる | [A.py](ABC042/A.py) |
| [ABC042 B](ABC042/B.md) | 文字列大好きいろはちゃんイージー | 同じ長さなら、小さい順につなぐ | [B.py](ABC042/B.py) |
| [ABC042 C](ABC042/C.md) | こだわり者いろはちゃん | 全探索 | [C.py](ABC042/C.py) |
| [ABC042 D](ABC042/D.md) | いろはちゃんとマス目 | 組み合わせの足し算 | [D.py](ABC042/D.py) |
| [ABC043 A](ABC043/A.md) | キャンディーとN人の子供イージー | 1 から N までの和 | [A.py](ABC043/A.py) |
| [ABC043 B](ABC043/B.md) | バイナリハックイージー | キー入力をそのまま行う | [B.py](ABC043/B.py) |
| [ABC043 C](ABC043/C.md) | いっしょ | 全探索 | [C.py](ABC043/C.py) |
| [ABC043 D](ABC043/D.md) | アンバランス | 言い換え | [D.py](ABC043/D.py) |
| [ABC044 A](ABC044/A.md) | 高橋君とホテルイージー | K 泊までとその後 | [A.py](ABC044/A.py) |
| [ABC044 B](ABC044/B.md) | 美しい文字列 | 全部の文字が偶数回か | [B.py](ABC044/B.py) |
| [ABC044 C](ABC044/C.md) | 高橋君とカード | DP（平均の言い換え） | [C.py](ABC044/C.py) |
| [ABC044 D](ABC044/D.md) | 桁和 | √N で場合分け | [D.py](ABC044/D.py) |
| [ABC045 A](ABC045/A.md) | 台形 | 台形の面積 | [A.py](ABC045/A.py) |
| [ABC045 B](ABC045/B.md) | 3人でカードゲームイージー | 手順の通りにゲームを進める | [B.py](ABC045/B.py) |
| [ABC045 C](ABC045/C.md) | たくさんの数式 | bit全探索 | [C.py](ABC045/C.py) |
| [ABC045 D](ABC045/D.md) | すぬけ君の塗り絵 | 必要な場所だけ数える | [D.py](ABC045/D.py) |
| [ABC046 A](ABC046/A.md) | AtCoDeerくんとペンキ | 種類の数 | [A.py](ABC046/A.py) |
| [ABC046 B](ABC046/B.md) | AtCoDeerくんとボール色塗り | 左から順に色を決める | [B.py](ABC046/B.py) |
| [ABC046 C](ABC046/C.md) | AtCoDeerくんと選挙速報 | 貪欲法 | [C.py](ABC046/C.py) |
| [ABC046 D](ABC046/D.md) | AtCoDeerくんと変なじゃんけん | 貪欲法 | [D.py](ABC046/D.py) |
| [ABC047 A](ABC047/A.md) | キャンディーと2人の子供 | 一番大きいものが残り2つの和か | [A.py](ABC047/A.py) |
| [ABC047 B](ABC047/B.md) | すぬけ君の塗り絵 2 イージー | 残っている長方形の4つの辺を持つ | [B.py](ABC047/B.py) |
| [ABC047 C](ABC047/C.md) | 一次元リバーシ | 変わり目を数える | [C.py](ABC047/C.py) |
| [ABC047 D](ABC047/D.md) | 高橋君と見えざる手 | 値上がりの最大を数える | [D.py](ABC047/D.py) |
| [ABC048 A](ABC048/A.md) | AtCoder *** Contest | 真ん中の単語の1文字目 | [A.py](ABC048/A.py) |
| [ABC048 B](ABC048/B.md) | Between a and b ... | 0 からの個数の差 | [B.py](ABC048/B.py) |
| [ABC048 C](ABC048/C.md) | Boxes and Candies | 貪欲法 | [C.py](ABC048/C.py) |
| [ABC048 D](ABC048/D.md) | An Ordinary Game | ゲームの偶奇 | [D.py](ABC048/D.py) |
| [ABC049 A](ABC049/A.md) | 居合を終え、青い絵を覆う | 文字列に含まれるか | [A.py](ABC049/A.py) |
| [ABC049 B](ABC049/B.md) | たてなが | 同じ行を2回出力する | [B.py](ABC049/B.py) |
| [ABC049 C](ABC049/C.md) | 白昼夢 | 後ろから調べる | [C.py](ABC049/C.py) |
| [ABC049 D](ABC049/D.md) | 連結 | Union-Find を2つ | [D.py](ABC049/D.py) |
| [ABC050 A](ABC050/A.md) | Addition and Subtraction Easy | 記号で分ける | [A.py](ABC050/A.py) |
| [ABC050 B](ABC050/B.md) | Contest with Drinks Easy | 合計から1つだけ入れかえる | [B.py](ABC050/B.py) |
| [ABC050 C](ABC050/C.md) | Lining Up | 場合の数 | [C.py](ABC050/C.py) |
| [ABC050 D](ABC050/D.md) | Xor Sum | 桁ごとの DP | [D.py](ABC050/D.py) |

## ABC051～060

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC051 A](ABC051/A.md) | Haiku | 文字のおきかえ | [A.py](ABC051/A.py) |
| [ABC051 B](ABC051/B.md) | Sum of Three Integers | 2つ決めれば、残りは決まる | [B.py](ABC051/B.py) |
| [ABC051 C](ABC051/C.md) | Back and Forth | 作り方を考える | [C.py](ABC051/C.py) |
| [ABC051 D](ABC051/D.md) | Candidates of No Shortest Paths | ワーシャル・フロイド法 | [D.py](ABC051/D.py) |
| [ABC052 A](ABC052/A.md) | Two Rectangles | 大きい方の面積 | [A.py](ABC052/A.py) |
| [ABC052 B](ABC052/B.md) | Increment Decrement | 今までの最大を覚える | [B.py](ABC052/B.py) |
| [ABC052 C](ABC052/C.md) | Factors of Factorial | 素因数分解 | [C.py](ABC052/C.py) |
| [ABC052 D](ABC052/D.md) | Walk and Teleport | 貪欲法 | [D.py](ABC052/D.py) |
| [ABC053 A](ABC053/A.md) | ABC/ARC | 条件分岐 | [A.py](ABC053/A.py) |
| [ABC053 B](ABC053/B.md) | A to Z String | 最初の A から最後の Z まで | [B.py](ABC053/B.py) |
| [ABC053 C](ABC053/C.md) | X: Yet Another Die Game | 規則を見つける | [C.py](ABC053/C.py) |
| [ABC053 D](ABC053/D.md) | Card Eater | 偶奇に注目 | [D.py](ABC053/D.py) |
| [ABC054 A](ABC054/A.md) | One Card Poker | 1 を 14 と考える | [A.py](ABC054/A.py) |
| [ABC054 B](ABC054/B.md) | Template Matching | 重ねる場所を全部試す | [B.py](ABC054/B.py) |
| [ABC054 C](ABC054/C.md) | One-stroke Path | 順列の全探索 | [C.py](ABC054/C.py) |
| [ABC054 D](ABC054/D.md) | Mixing Experiment | ナップサックDP | [D.py](ABC054/D.py) |
| [ABC055 A](ABC055/A.md) | Restaurant | まとまりの数を数える | [A.py](ABC055/A.py) |
| [ABC055 B](ABC055/B.md) | Training Camp | 階乗の余り | [B.py](ABC055/B.py) |
| [ABC055 C](ABC055/C.md) | Scc Puzzle | 場合分け | [C.py](ABC055/C.py) |
| [ABC055 D](ABC055/D.md) | Menagerie | 最初の2つを決め打ち | [D.py](ABC055/D.py) |
| [ABC056 A](ABC056/A.md) | HonestOrDishonest | 同じなら H | [A.py](ABC056/A.py) |
| [ABC056 B](ABC056/B.md) | NarrowRectanglesEasy | すき間の長さ | [B.py](ABC056/B.py) |
| [ABC056 C](ABC056/C.md) | Go Home | 貪欲法の考え方 | [C.py](ABC056/C.py) |
| [ABC056 D](ABC056/D.md) | No Need | 部分和 + 二分探索 | [D.py](ABC056/D.py) |
| [ABC057 A](ABC057/A.md) | Remaining Time | 24 で割った余り | [A.py](ABC057/A.py) |
| [ABC057 B](ABC057/B.md) | Checkpoints | 一番近い番号を選ぶ | [B.py](ABC057/B.py) |
| [ABC057 C](ABC057/C.md) | Digits in Multiplication | 約数の全列挙 | [C.py](ABC057/C.py) |
| [ABC057 D](ABC057/D.md) | Maximum Average Sets | 並べ替え + 組み合わせ | [D.py](ABC057/D.py) |
| [ABC058 A](ABC058/A.md) | ι⊥l | 差が同じか | [A.py](ABC058/A.py) |
| [ABC058 B](ABC058/B.md) | ∵∴∵ | 交互にならべる | [B.py](ABC058/B.py) |
| [ABC058 C](ABC058/C.md) | 怪文書 | 文字の個数の最小 | [C.py](ABC058/C.py) |
| [ABC058 D](ABC058/D.md) | 井井井 | 寄与を数える | [D.py](ABC058/D.py) |
| [ABC059 A](ABC059/A.md) | Three-letter acronym | 先頭の文字を集める | [A.py](ABC059/A.py) |
| [ABC059 B](ABC059/B.md) | Comparison | とても大きい整数の比較 | [B.py](ABC059/B.py) |
| [ABC059 C](ABC059/C.md) | Sequence | 2通り試す貪欲法 | [C.py](ABC059/C.py) |
| [ABC059 D](ABC059/D.md) | Alice&Brown | 実験して規則を見つける | [D.py](ABC059/D.py) |
| [ABC060 A](ABC060/A.md) | Shiritori | 最後と最初の文字 | [A.py](ABC060/A.py) |
| [ABC060 B](ABC060/B.md) | Choose Integers | 余りは B 回でくり返す | [B.py](ABC060/B.py) |
| [ABC060 C](ABC060/C.md) | Sentou | 区間の重なり | [C.py](ABC060/C.py) |
| [ABC060 D](ABC060/D.md) | Simple Knapsack | 重さの種類が少ないナップサック | [D.py](ABC060/D.py) |

## ABC061～070

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC061 A](ABC061/A.md) | Between Two Integers | 範囲に入っているか | [A.py](ABC061/A.py) |
| [ABC061 B](ABC061/B.md) | Counting Roads | 両はしの都市を1ずつ増やす | [B.py](ABC061/B.py) |
| [ABC061 C](ABC061/C.md) | Big Array | まとめて数える | [C.py](ABC061/C.py) |
| [ABC061 D](ABC061/D.md) | Score Attack | ベルマン・フォード法 | [D.py](ABC061/D.py) |
| [ABC062 A](ABC062/A.md) | Grouping | グループを表にする | [A.py](ABC062/A.py) |
| [ABC062 B](ABC062/B.md) | Picture Frame | まわりを # で囲む | [B.py](ABC062/B.py) |
| [ABC062 C](ABC062/C.md) | Chocolate Bar | 全探索 + 場合分け | [C.py](ABC062/C.py) |
| [ABC062 D](ABC062/D.md) | 3N Numbers | 境目を決める + ヒープ | [D.py](ABC062/D.py) |
| [ABC063 A](ABC063/A.md) | Restricted | 計算してから分ける | [A.py](ABC063/A.py) |
| [ABC063 B](ABC063/B.md) | Varied | 重なりがないか | [B.py](ABC063/B.py) |
| [ABC063 C](ABC063/C.md) | Bugged | 倍数の条件 | [C.py](ABC063/C.py) |
| [ABC063 D](ABC063/D.md) | Widespread | 二分探索 | [D.py](ABC063/D.py) |
| [ABC064 A](ABC064/A.md) | RGB Cards | 並べた数を作る | [A.py](ABC064/A.py) |
| [ABC064 B](ABC064/B.md) | Traveling AtCoDeer Problem | はしからはしまで | [B.py](ABC064/B.py) |
| [ABC064 C](ABC064/C.md) | Colorful Leaderboard | 場合分け | [C.py](ABC064/C.py) |
| [ABC064 D](ABC064/D.md) | Insertion | かっこ列の基本 | [D.py](ABC064/D.py) |
| [ABC065 A](ABC065/A.md) | Expired? | 期限を過ぎた日数で分ける | [A.py](ABC065/A.py) |
| [ABC065 B](ABC065/B.md) | Trained? | N 回で着かなければ着かない | [B.py](ABC065/B.py) |
| [ABC065 C](ABC065/C.md) | Reconciled? | 順列と場合分け | [C.py](ABC065/C.py) |
| [ABC065 D](ABC065/D.md) | Built? | 最小全域木（辺を減らす） | [D.py](ABC065/D.py) |
| [ABC066 A](ABC066/A.md) | ringring | 一番高いものを除く | [A.py](ABC066/A.py) |
| [ABC066 B](ABC066/B.md) | ss | 短くしながら調べる | [B.py](ABC066/B.py) |
| [ABC066 C](ABC066/C.md) | pushpush | 両端キュー | [C.py](ABC066/C.py) |
| [ABC066 D](ABC066/D.md) | 11 | 重複を引く | [D.py](ABC066/D.py) |
| [ABC067 A](ABC067/A.md) | Sharing Cookies | 3つの渡し方を調べる | [A.py](ABC067/A.py) |
| [ABC067 B](ABC067/B.md) | Snake Toy | 大きい順に K 個 | [B.py](ABC067/B.py) |
| [ABC067 C](ABC067/C.md) | Splitting Pile | 累積和 | [C.py](ABC067/C.py) |
| [ABC067 D](ABC067/D.md) | Fennec VS. Snuke | 2点からの距離 | [D.py](ABC067/D.py) |
| [ABC068 A](ABC068/A.md) | ABCxxx | 文字列をつなげる | [A.py](ABC068/A.py) |
| [ABC068 B](ABC068/B.md) | Break Number | 一番大きい 2 の累乗 | [B.py](ABC068/B.py) |
| [ABC068 C](ABC068/C.md) | Cat Snuke and a Voyage | 集合の共通部分 | [C.py](ABC068/C.py) |
| [ABC068 D](ABC068/D.md) | Decrease (Contestant ver.) | 逆から作る | [D.py](ABC068/D.py) |
| [ABC069 A](ABC069/A.md) | K-City | 間の個数を掛ける | [A.py](ABC069/A.py) |
| [ABC069 B](ABC069/B.md) | i18n | 先頭、間の文字数、末尾 | [B.py](ABC069/B.py) |
| [ABC069 C](ABC069/C.md) | 4-adjacent | 個数で判定 | [C.py](ABC069/C.py) |
| [ABC069 D](ABC069/D.md) | Grid Coloring | 蛇の形に塗る | [D.py](ABC069/D.py) |
| [ABC070 A](ABC070/A.md) | Palindromic Number | 逆から読んでも同じか | [A.py](ABC070/A.py) |
| [ABC070 B](ABC070/B.md) | Two Switches | 2つの区間の重なり | [B.py](ABC070/B.py) |
| [ABC070 C](ABC070/C.md) | Multiple Clocks | 最小公倍数 | [C.py](ABC070/C.py) |
| [ABC070 D](ABC070/D.md) | Transit Tree Path | 根からの距離 | [D.py](ABC070/D.py) |

## ABC071～080

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC071 A](ABC071/A.md) | Meal Delivery | 距離をくらべる | [A.py](ABC071/A.py) |
| [ABC071 B](ABC071/B.md) | Not Found | a から順に探す | [B.py](ABC071/B.py) |
| [ABC071 C](ABC071/C.md) | Make a Rectangle | 並べ替え + 貪欲法 | [C.py](ABC071/C.py) |
| [ABC071 D](ABC071/D.md) | Coloring Dominoes | 左から決める | [D.py](ABC071/D.py) |
| [ABC072 A](ABC072/A.md) | Sandglass2 | 0 より小さくならない | [A.py](ABC072/A.py) |
| [ABC072 B](ABC072/B.md) | OddString | 1つおきに取り出す | [B.py](ABC072/B.py) |
| [ABC072 C](ABC072/C.md) | Together | 影響する先に加える | [C.py](ABC072/C.py) |
| [ABC072 D](ABC072/D.md) | Derangement | 貪欲法 | [D.py](ABC072/D.py) |
| [ABC073 A](ABC073/A.md) | September 9 | 9 が含まれるか | [A.py](ABC073/A.py) |
| [ABC073 B](ABC073/B.md) | Theater | 区間の人数を足す | [B.py](ABC073/B.py) |
| [ABC073 C](ABC073/C.md) | Write and Erase | 集合 | [C.py](ABC073/C.py) |
| [ABC073 D](ABC073/D.md) | joisino's travel | 最短経路 + 順列 | [D.py](ABC073/D.py) |
| [ABC074 A](ABC074/A.md) | Bichrome Cells | 全体から引く | [A.py](ABC074/A.py) |
| [ABC074 B](ABC074/B.md) | Collecting Balls (Easy Version) | 近い方のロボットを使う | [B.py](ABC074/B.py) |
| [ABC074 C](ABC074/C.md) | Sugar Water | 全探索 | [C.py](ABC074/C.py) |
| [ABC074 D](ABC074/D.md) | Restoring Road Network | 最短距離の表から復元 | [D.py](ABC074/D.py) |
| [ABC075 A](ABC075/A.md) | One out of Three | 1つだけ違う数 | [A.py](ABC075/A.py) |
| [ABC075 B](ABC075/B.md) | Minesweeper | まわり8マスを数える | [B.py](ABC075/B.py) |
| [ABC075 C](ABC075/C.md) | Bridge | 辺を除いて連結か調べる | [C.py](ABC075/C.py) |
| [ABC075 D](ABC075/D.md) | Axis-Parallel Rectangle | 座標の候補をしぼる | [D.py](ABC075/D.py) |
| [ABC076 A](ABC076/A.md) | Rating Goal | 平均から逆算する | [A.py](ABC076/A.py) |
| [ABC076 B](ABC076/B.md) | Addition and Multiplication | 毎回小さい方を選ぶ | [B.py](ABC076/B.py) |
| [ABC076 C](ABC076/C.md) | Dubious Document 2 | 全部の位置を試す | [C.py](ABC076/C.py) |
| [ABC076 D](ABC076/D.md) | AtCoder Express | 速度の上限を求める | [D.py](ABC076/D.py) |
| [ABC077 A](ABC077/A.md) | Rotation | 180度回転は逆から読む | [A.py](ABC077/A.py) |
| [ABC077 B](ABC077/B.md) | Around Square | 平方根を整数で求める | [B.py](ABC077/B.py) |
| [ABC077 C](ABC077/C.md) | Snuke Festival | 真ん中を固定 + 二分探索 | [C.py](ABC077/C.py) |
| [ABC077 D](ABC077/D.md) | Small Multiple | 01-BFS（余りのグラフ） | [D.py](ABC077/D.py) |
| [ABC078 A](ABC078/A.md) | HEX | 文字の大小 | [A.py](ABC078/A.py) |
| [ABC078 B](ABC078/B.md) | ISU | 1人分のまとまりを考える | [B.py](ABC078/B.py) |
| [ABC078 C](ABC078/C.md) | HSI | 期待値 | [C.py](ABC078/C.py) |
| [ABC078 D](ABC078/D.md) | ABS | ゲームを後ろから考える | [D.py](ABC078/D.py) |
| [ABC079 A](ABC079/A.md) | Good Integer | 2通りの場所を調べる | [A.py](ABC079/A.py) |
| [ABC079 B](ABC079/B.md) | Lucas Number | 前の2つを足す | [B.py](ABC079/B.py) |
| [ABC079 C](ABC079/C.md) | Train Ticket | bit全探索 | [C.py](ABC079/C.py) |
| [ABC079 D](ABC079/D.md) | Wall | ワーシャル・フロイド法 | [D.py](ABC079/D.py) |
| [ABC080 A](ABC080/A.md) | Parking | 安い方を選ぶ | [A.py](ABC080/A.py) |
| [ABC080 B](ABC080/B.md) | Harshad Number | 桁の和で割る | [B.py](ABC080/B.py) |
| [ABC080 C](ABC080/C.md) | Shopping Street | bit全探索 | [C.py](ABC080/C.py) |
| [ABC080 D](ABC080/D.md) | Recording | いもす法（チャンネルごとにまとめる） | [D.py](ABC080/D.py) |

## ABC081～090

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC081 A](ABC081/A.md) | Placing Marbles | 1 の個数を数える | [A.py](ABC081/A.py) |
| [ABC081 B](ABC081/B.md) | Shift only | 全部が偶数の間、2 で割る | [B.py](ABC081/B.py) |
| [ABC081 C](ABC081/C.md) | Not so Diverse | 個数の少ないものから | [C.py](ABC081/C.py) |
| [ABC081 D](ABC081/D.md) | Non-decreasing | 符号をそろえる | [D.py](ABC081/D.py) |
| [ABC082 A](ABC082/A.md) | Round Up the Mean | 平均の切り上げ | [A.py](ABC082/A.py) |
| [ABC082 B](ABC082/B.md) | Two Anagrams | 片方は最小、もう片方は最大 | [B.py](ABC082/B.py) |
| [ABC082 C](ABC082/C.md) | Good Sequence | 個数を数える | [C.py](ABC082/C.py) |
| [ABC082 D](ABC082/D.md) | FT Robot | x と y を分ける DP | [D.py](ABC082/D.py) |
| [ABC083 A](ABC083/A.md) | Libra | 左右の重さをくらべる | [A.py](ABC083/A.py) |
| [ABC083 B](ABC083/B.md) | Some Sums | 1つずつ調べて足す | [B.py](ABC083/B.py) |
| [ABC083 C](ABC083/C.md) | Multiple Gift | 2倍がいちばん遅い | [C.py](ABC083/C.py) |
| [ABC083 D](ABC083/D.md) | Wide Flip | 境目に注目 | [D.py](ABC083/D.py) |
| [ABC084 A](ABC084/A.md) | New Year | 残りの時間 | [A.py](ABC084/A.py) |
| [ABC084 B](ABC084/B.md) | Postal Code | 形の確認 | [B.py](ABC084/B.py) |
| [ABC084 C](ABC084/C.md) | Special Trains | 順番に計算する | [C.py](ABC084/C.py) |
| [ABC084 D](ABC084/D.md) | 2017-like Number | 素数の表 + 累積和 | [D.py](ABC084/D.py) |
| [ABC085 A](ABC085/A.md) | Already 2018 | 文字列の一部を取りかえる | [A.py](ABC085/A.py) |
| [ABC085 B](ABC085/B.md) | Kagami Mochi | 種類の数 | [B.py](ABC085/B.py) |
| [ABC085 C](ABC085/C.md) | Otoshidama | 全探索 | [C.py](ABC085/C.py) |
| [ABC085 D](ABC085/D.md) | Katana Thrower | 貪欲法 | [D.py](ABC085/D.py) |
| [ABC086 A](ABC086/A.md) | Product | 積の偶数・奇数 | [A.py](ABC086/A.py) |
| [ABC086 B](ABC086/B.md) | 1 21 | つなげて平方数か調べる | [B.py](ABC086/B.py) |
| [ABC086 C](ABC086/C.md) | Traveling | 距離と偶奇 | [C.py](ABC086/C.py) |
| [ABC086 D](ABC086/D.md) | Checker | 二次元累積和 | [D.py](ABC086/D.py) |
| [ABC087 A](ABC087/A.md) | Buying Sweets | 割った余り | [A.py](ABC087/A.py) |
| [ABC087 B](ABC087/B.md) | Coins | 枚数の組み合わせを全部試す | [B.py](ABC087/B.py) |
| [ABC087 C](ABC087/C.md) | Candies | 曲がる場所を全部試す | [C.py](ABC087/C.py) |
| [ABC087 D](ABC087/D.md) | People on a Line | グラフで位置を決める | [D.py](ABC087/D.py) |
| [ABC088 A](ABC088/A.md) | Infinite Coins | 余りが足りるか | [A.py](ABC088/A.py) |
| [ABC088 B](ABC088/B.md) | Card Game for Two | 大きい順に交互に取る | [B.py](ABC088/B.py) |
| [ABC088 C](ABC088/C.md) | Takahashi's Information | 1つ決めると全部決まる | [C.py](ABC088/C.py) |
| [ABC088 D](ABC088/D.md) | Grid Repainting | BFS | [D.py](ABC088/D.py) |
| [ABC089 A](ABC089/A.md) | Grouping 2 | 3人ずつに分ける | [A.py](ABC089/A.py) |
| [ABC089 B](ABC089/B.md) | Hina Arare | 種類の数で分ける | [B.py](ABC089/B.py) |
| [ABC089 C](ABC089/C.md) | March | 種類ごとに数えて組み合わせ | [C.py](ABC089/C.py) |
| [ABC089 D](ABC089/D.md) | Practical Skill Test | 飛び飛びの累積和 | [D.py](ABC089/D.py) |
| [ABC090 A](ABC090/A.md) | Diagonal String | ななめの文字 | [A.py](ABC090/A.py) |
| [ABC090 B](ABC090/B.md) | Palindromic Numbers | 全部調べて回文を数える | [B.py](ABC090/B.py) |
| [ABC090 C](ABC090/C.md) | Flip,Flip, and Flip...... | 端の場合分け | [C.py](ABC090/C.py) |
| [ABC090 D](ABC090/D.md) | Remainder Reminder | 割る数を固定する | [D.py](ABC090/D.py) |

## ABC091～100

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC091 A](ABC091/A.md) | Two Coins | 合計が足りるか | [A.py](ABC091/A.py) |
| [ABC091 B](ABC091/B.md) | Two Colors Card Game | 言葉ごとに差を計算する | [B.py](ABC091/B.py) |
| [ABC091 C](ABC091/C.md) | 2D Plane 2N Points | 貪欲法 | [C.py](ABC091/C.py) |
| [ABC091 D](ABC091/D.md) | Two Sequences | 桁ごとに考える | [D.py](ABC091/D.py) |
| [ABC092 A](ABC092/A.md) | Traveling Budget | 別々に安い方を選ぶ | [A.py](ABC092/A.py) |
| [ABC092 B](ABC092/B.md) | Chocolate | 何回食べるかを計算する | [B.py](ABC092/B.py) |
| [ABC092 C](ABC092/C.md) | Traveling Plan | 差分だけ計算する | [C.py](ABC092/C.py) |
| [ABC092 D](ABC092/D.md) | Grid Components | 作り方を考える | [D.py](ABC092/D.py) |
| [ABC093 A](ABC093/A.md) | abc of ABC | 並べ替えてくらべる | [A.py](ABC093/A.py) |
| [ABC093 B](ABC093/B.md) | Small and Large Integers | はしだけを調べる | [B.py](ABC093/B.py) |
| [ABC093 C](ABC093/C.md) | Same Integers | 合計で考える | [C.py](ABC093/C.py) |
| [ABC093 D](ABC093/D.md) | Worst Case | 場合分けの式 | [D.py](ABC093/D.py) |
| [ABC094 A](ABC094/A.md) | Cats and Dogs | あり得る範囲 | [A.py](ABC094/A.py) |
| [ABC094 B](ABC094/B.md) | Toll Gates | 左右の個数をくらべる | [B.py](ABC094/B.py) |
| [ABC094 C](ABC094/C.md) | Many Medians | 並べ替えて真ん中を見る | [C.py](ABC094/C.py) |
| [ABC094 D](ABC094/D.md) | Binomial Coefficients | 二項係数の性質 | [D.py](ABC094/D.py) |
| [ABC095 A](ABC095/A.md) | Something on It | 個数で値段を計算する | [A.py](ABC095/A.py) |
| [ABC095 B](ABC095/B.md) | Bitter Alchemy | 1個ずつ作り、残りは一番安いもの | [B.py](ABC095/B.py) |
| [ABC095 C](ABC095/C.md) | Half and Half | 全探索 | [C.py](ABC095/C.py) |
| [ABC095 D](ABC095/D.md) | Static Sushi | 両側の累積和 | [D.py](ABC095/D.py) |
| [ABC096 A](ABC096/A.md) | Day of Takahashi | 月ごとに1回ある | [A.py](ABC096/A.py) |
| [ABC096 B](ABC096/B.md) | Maximum Sum | 一番大きいものだけを2倍にする | [B.py](ABC096/B.py) |
| [ABC096 C](ABC096/C.md) | Grid Repainting 2 | 隣を調べる | [C.py](ABC096/C.py) |
| [ABC096 D](ABC096/D.md) | Five, Five Everywhere | 余りをそろえる | [D.py](ABC096/D.py) |
| [ABC097 A](ABC097/A.md) | Colorful Transceivers | 直接か、間を通して | [A.py](ABC097/A.py) |
| [ABC097 B](ABC097/B.md) | Exponential | べき乗を全部作る | [B.py](ABC097/B.py) |
| [ABC097 C](ABC097/C.md) | K-th Substring | 短い文字列だけ調べる | [C.py](ABC097/C.py) |
| [ABC097 D](ABC097/D.md) | Equals | Union-Find | [D.py](ABC097/D.py) |
| [ABC098 A](ABC098/A.md) | Add Sub Mul | 3つの中の最大 | [A.py](ABC098/A.py) |
| [ABC098 B](ABC098/B.md) | Cut and Count | 切る場所を全部試す | [B.py](ABC098/B.py) |
| [ABC098 C](ABC098/C.md) | Attention | 累積和 | [C.py](ABC098/C.py) |
| [ABC098 D](ABC098/D.md) | Xor Sum 2 | しゃくとり法 | [D.py](ABC098/D.py) |
| [ABC099 A](ABC099/A.md) | ABD | 境目で分ける | [A.py](ABC099/A.py) |
| [ABC099 B](ABC099/B.md) | Stone Monument | 差から何番目かを求める | [B.py](ABC099/B.py) |
| [ABC099 C](ABC099/C.md) | Strange Bank | DP | [C.py](ABC099/C.py) |
| [ABC099 D](ABC099/D.md) | Good Grid | 種類をまとめる | [D.py](ABC099/D.py) |
| [ABC100 A](ABC100/A.md) | Happy Birthday! | 1つおきに食べる | [A.py](ABC100/A.py) |
| [ABC100 B](ABC100/B.md) | Ringo's Favorite Numbers | 100番目だけ例外 | [B.py](ABC100/B.py) |
| [ABC100 C](ABC100/C.md) | *3 or /2 | 2で割れる回数 | [C.py](ABC100/C.py) |
| [ABC100 D](ABC100/D.md) | Patisserie ABC | 符号を全部試す | [D.py](ABC100/D.py) |

## ABC101～110

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC101 A](ABC101/A.md) | Eating Symbols Easy | プラスの数とマイナスの数 | [A.py](ABC101/A.py) |
| [ABC101 B](ABC101/B.md) | Digit Sums | 桁の和で割る | [B.py](ABC101/B.py) |
| [ABC101 C](ABC101/C.md) | Minimization | 切り上げの割り算 | [C.py](ABC101/C.py) |
| [ABC101 D](ABC101/D.md) | Snuke Numbers | 候補をしぼる | [D.py](ABC101/D.py) |
| [ABC102 A](ABC102/A.md) | Multiple of 2 and N | 2 と N の最小公倍数 | [A.py](ABC102/A.py) |
| [ABC102 B](ABC102/B.md) | Maximum Difference | 最大と最小の差 | [B.py](ABC102/B.py) |
| [ABC102 C](ABC102/C.md) | Linear Approximation | 中央値 | [C.py](ABC102/C.py) |
| [ABC102 D](ABC102/D.md) | Equal Cut | 真ん中を固定 + しゃくとり | [D.py](ABC102/D.py) |
| [ABC103 A](ABC103/A.md) | Task Scheduling Problem | 小さい順に進む | [A.py](ABC103/A.py) |
| [ABC103 B](ABC103/B.md) | String Rotation | 2つつなげて探す | [B.py](ABC103/B.py) |
| [ABC103 C](ABC103/C.md) | Modulo Summation | 作れる最大の余り | [C.py](ABC103/C.py) |
| [ABC103 D](ABC103/D.md) | Islands War | 区間スケジューリング | [D.py](ABC103/D.py) |
| [ABC104 A](ABC104/A.md) | Rated for Me | 小さい方から分ける | [A.py](ABC104/A.py) |
| [ABC104 B](ABC104/B.md) | AcCepted | 3つの条件を確認する | [B.py](ABC104/B.py) |
| [ABC104 C](ABC104/C.md) | All Green | bit全探索 + 貪欲法 | [C.py](ABC104/C.py) |
| [ABC104 D](ABC104/D.md) | We Love ABC | 状態のDP | [D.py](ABC104/D.py) |
| [ABC105 A](ABC105/A.md) | AtCoder Crackers | 割り切れるか | [A.py](ABC105/A.py) |
| [ABC105 B](ABC105/B.md) | Cakes and Donuts | 個数を全部試す | [B.py](ABC105/B.py) |
| [ABC105 C](ABC105/C.md) | Base -2 Number | −2進数 | [C.py](ABC105/C.py) |
| [ABC105 D](ABC105/D.md) | Candy Distribution | 累積和の余り | [D.py](ABC105/D.py) |
| [ABC106 A](ABC106/A.md) | Garden | 道をはしに寄せる | [A.py](ABC106/A.py) |
| [ABC106 B](ABC106/B.md) | 105 | 約数を数える | [B.py](ABC106/B.py) |
| [ABC106 C](ABC106/C.md) | To Infinity | 1 だけ増えない | [C.py](ABC106/C.py) |
| [ABC106 D](ABC106/D.md) | AtCoder Express 2 | 二次元累積和 | [D.py](ABC106/D.py) |
| [ABC107 A](ABC107/A.md) | Train | 後ろから数える | [A.py](ABC107/A.py) |
| [ABC107 B](ABC107/B.md) | Grid Compression | 残す行と列を選ぶ | [B.py](ABC107/B.py) |
| [ABC107 C](ABC107/C.md) | Candles | 連続する K 本 | [C.py](ABC107/C.py) |
| [ABC107 D](ABC107/D.md) | Median of Medians | 二分探索 + 個数を数える | [D.py](ABC107/D.py) |
| [ABC108 A](ABC108/A.md) | Pair | 偶数の数と奇数の数を掛ける | [A.py](ABC108/A.py) |
| [ABC108 B](ABC108/B.md) | Ruined Square | 矢印を90度回す | [B.py](ABC108/B.py) |
| [ABC108 C](ABC108/C.md) | Triangular Relationship | 余りで場合分け | [C.py](ABC108/C.py) |
| [ABC108 D](ABC108/D.md) | All Your Paths are Different Lengths | 2進数で作る | [D.py](ABC108/D.py) |
| [ABC109 A](ABC109/A.md) | ABC333 | 両方奇数か | [A.py](ABC109/A.py) |
| [ABC109 B](ABC109/B.md) | Shiritori | 2つの決まりを確認する | [B.py](ABC109/B.py) |
| [ABC109 C](ABC109/C.md) | Skip | 最大公約数 | [C.py](ABC109/C.py) |
| [ABC109 D](ABC109/D.md) | Make Them Even | 端に寄せる | [D.py](ABC109/D.py) |
| [ABC110 A](ABC110/A.md) | Maximize the Formula | 一番大きい数を十の位に | [A.py](ABC110/A.py) |
| [ABC110 B](ABC110/B.md) | 1 Dimensional World's Tale | 全部より大きく、全部以下 | [B.py](ABC110/B.py) |
| [ABC110 C](ABC110/C.md) | String Transformation | 1対1の対応 | [C.py](ABC110/C.py) |
| [ABC110 D](ABC110/D.md) | Factorization | 重複組み合わせ | [D.py](ABC110/D.py) |

## ABC111～120

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC111 A](ABC111/A.md) | AtCoder Beginner Contest 999 | 1 と 9 を入れかえる | [A.py](ABC111/A.py) |
| [ABC111 B](ABC111/B.md) | AtCoder Beginner Contest 111 | 111 の倍数に切り上げる | [B.py](ABC111/B.py) |
| [ABC111 C](ABC111/C.md) | /\/\/\/ | 1番多いものと2番目 | [C.py](ABC111/C.py) |
| [ABC111 D](ABC111/D.md) | Robot Arms | 2の累乗の腕 | [D.py](ABC111/D.py) |
| [ABC112 A](ABC112/A.md) | Programming Education | 入力の形が変わる | [A.py](ABC112/A.py) |
| [ABC112 B](ABC112/B.md) | Time Limit Exceeded | 条件に合うものの最小 | [B.py](ABC112/B.py) |
| [ABC112 C](ABC112/C.md) | Pyramid | 全探索 | [C.py](ABC112/C.py) |
| [ABC112 D](ABC112/D.md) | Partition | 約数の全列挙 | [D.py](ABC112/D.py) |
| [ABC113 A](ABC113/A.md) | Discount Fare | 半額を足す | [A.py](ABC113/A.py) |
| [ABC113 B](ABC113/B.md) | Palace | 差が一番小さい番号 | [B.py](ABC113/B.py) |
| [ABC113 C](ABC113/C.md) | ID | 並べ替え + 番号付け | [C.py](ABC113/C.py) |
| [ABC113 D](ABC113/D.md) | Number of Amidakuji | 1段ずつのDP | [D.py](ABC113/D.py) |
| [ABC114 A](ABC114/A.md) | 753 | どれかと同じか | [A.py](ABC114/A.py) |
| [ABC114 B](ABC114/B.md) | 754 | 3文字ずつ取り出す | [B.py](ABC114/B.py) |
| [ABC114 C](ABC114/C.md) | 755 | 全部作る | [C.py](ABC114/C.py) |
| [ABC114 D](ABC114/D.md) | 756 | 約数の個数の公式 | [D.py](ABC114/D.py) |
| [ABC115 A](ABC115/A.md) | Christmas Eve Eve Eve | 言葉をくり返す | [A.py](ABC115/A.py) |
| [ABC115 B](ABC115/B.md) | Christmas Eve Eve | 一番高いものを半額に | [B.py](ABC115/B.py) |
| [ABC115 C](ABC115/C.md) | Christmas Eve | 並べ替え | [C.py](ABC115/C.py) |
| [ABC115 D](ABC115/D.md) | Christmas | 再帰 | [D.py](ABC115/D.py) |
| [ABC116 A](ABC116/A.md) | Right Triangle | 直角三角形の面積 | [A.py](ABC116/A.py) |
| [ABC116 B](ABC116/B.md) | Collatz Problem | 出てきた数を集合に覚える | [B.py](ABC116/B.py) |
| [ABC116 C](ABC116/C.md) | Grand Garden | 増えた分だけ足す | [C.py](ABC116/C.py) |
| [ABC116 D](ABC116/D.md) | Various Sushi | 貪欲法 + 入れ替え | [D.py](ABC116/D.py) |
| [ABC117 A](ABC117/A.md) | Entrance Examination | 割り算 | [A.py](ABC117/A.py) |
| [ABC117 B](ABC117/B.md) | Polygon | 一番長い辺と残りの和 | [B.py](ABC117/B.py) |
| [ABC117 C](ABC117/C.md) | Streamline | 間の大きい所で分ける | [C.py](ABC117/C.py) |
| [ABC117 D](ABC117/D.md) | XXOR | 上の桁から決める | [D.py](ABC117/D.py) |
| [ABC118 A](ABC118/A.md) | B +/- A | 約数かどうか | [A.py](ABC118/A.py) |
| [ABC118 B](ABC118/B.md) | Foods Loved by Everyone | 全員に選ばれたものを数える | [B.py](ABC118/B.py) |
| [ABC118 C](ABC118/C.md) | Monsters Battle Royale | 最大公約数 | [C.py](ABC118/C.py) |
| [ABC118 D](ABC118/D.md) | Match Matching | DP + 復元 | [D.py](ABC118/D.py) |
| [ABC119 A](ABC119/A.md) | Still TBD | 日付は文字列のままくらべる | [A.py](ABC119/A.py) |
| [ABC119 B](ABC119/B.md) | Digital Gifts | 単位で分けて足す | [B.py](ABC119/B.py) |
| [ABC119 C](ABC119/C.md) | Synthetic Kadomatsu | 4進数の全探索 | [C.py](ABC119/C.py) |
| [ABC119 D](ABC119/D.md) | Lazy Faith | 二分探索 + 場合分け | [D.py](ABC119/D.py) |
| [ABC120 A](ABC120/A.md) | Favorite Sound | 少ない方 | [A.py](ABC120/A.py) |
| [ABC120 B](ABC120/B.md) | K-th Common Divisor | 大きい方から数える | [B.py](ABC120/B.py) |
| [ABC120 C](ABC120/C.md) | Unification | 残るものを考える | [C.py](ABC120/C.py) |
| [ABC120 D](ABC120/D.md) | Decayed Bridges | 逆から Union-Find | [D.py](ABC120/D.py) |

## ABC121～130

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC121 A](ABC121/A.md) | White Cells | はしに寄せて考える | [A.py](ABC121/A.py) |
| [ABC121 B](ABC121/B.md) | Can you solve this? | 対応するものを掛けて足す | [B.py](ABC121/B.py) |
| [ABC121 C](ABC121/C.md) | Energy Drink Collector | 貪欲法 | [C.py](ABC121/C.py) |
| [ABC121 D](ABC121/D.md) | XOR World | XOR の累積 | [D.py](ABC121/D.py) |
| [ABC122 A](ABC122/A.md) | Double Helix | 対応表を使う | [A.py](ABC122/A.py) |
| [ABC122 B](ABC122/B.md) | ATCoder | 部分文字列を全部調べる | [B.py](ABC122/B.py) |
| [ABC122 C](ABC122/C.md) | GeT AC | 累積和 | [C.py](ABC122/C.py) |
| [ABC122 D](ABC122/D.md) | We Like AGC | 最後の3文字を覚えるDP | [D.py](ABC122/D.py) |
| [ABC123 A](ABC123/A.md) | Five Antennas | 一番遠い組だけを見る | [A.py](ABC123/A.py) |
| [ABC123 B](ABC123/B.md) | Five Dishes | 最後の1つだけ切り上げない | [B.py](ABC123/B.py) |
| [ABC123 C](ABC123/C.md) | Five Transportations | 一番狭い所 | [C.py](ABC123/C.py) |
| [ABC123 D](ABC123/D.md) | Cake 123 | 上位だけを調べる | [D.py](ABC123/D.py) |
| [ABC124 A](ABC124/A.md) | Buttons | 大きい方を押す | [A.py](ABC124/A.py) |
| [ABC124 B](ABC124/B.md) | Great Ocean View | 今までの最大以上か | [B.py](ABC124/B.py) |
| [ABC124 C](ABC124/C.md) | Coloring Colorfully | 2通りの完成形 | [C.py](ABC124/C.py) |
| [ABC124 D](ABC124/D.md) | Handstand | かたまりにまとめる | [D.py](ABC124/D.py) |
| [ABC125 A](ABC125/A.md) | Biscuit Generator | 何回起きるかを数える | [A.py](ABC125/A.py) |
| [ABC125 B](ABC125/B.md) | Resale | 得するものだけ選ぶ | [B.py](ABC125/B.py) |
| [ABC125 C](ABC125/C.md) | GCD on Blackboard | 前後からの累積 | [C.py](ABC125/C.py) |
| [ABC125 D](ABC125/D.md) | Flipping Signs | 負の数の個数の偶奇 | [D.py](ABC125/D.py) |
| [ABC126 A](ABC126/A.md) | Changing a Character | 1文字だけ小文字にする | [A.py](ABC126/A.py) |
| [ABC126 B](ABC126/B.md) | YYMM or MMYY | 月になれるのは 01〜12 | [B.py](ABC126/B.py) |
| [ABC126 C](ABC126/C.md) | Dice and Coin | 確率 | [C.py](ABC126/C.py) |
| [ABC126 D](ABC126/D.md) | Even Relation | 根からの距離の偶奇 | [D.py](ABC126/D.py) |
| [ABC126 E](ABC126/E.md) | 1 or 2 | Union-Find | [E.py](ABC126/E.py) |
| [ABC126 F](ABC126/F.md) | XOR Matching | 左右対称に並べる | [F.py](ABC126/F.py) |
| [ABC127 A](ABC127/A.md) | Ferris Wheel | 年齢で分ける | [A.py](ABC127/A.py) |
| [ABC127 B](ABC127/B.md) | Algae | 式の通りにくり返す | [B.py](ABC127/B.py) |
| [ABC127 C](ABC127/C.md) | Prison | 区間の共通部分 | [C.py](ABC127/C.py) |
| [ABC127 D](ABC127/D.md) | Integer Cards | まとめて並べ替え | [D.py](ABC127/D.py) |
| [ABC127 E](ABC127/E.md) | Cell Distance | 寄与を数える | [E.py](ABC127/E.py) |
| [ABC127 F](ABC127/F.md) | Absolute Minima | 中央値を保つ2つのヒープ | [F.py](ABC127/F.py) |
| [ABC128 A](ABC128/A.md) | Apple Pie | 全部を欠片に直す | [A.py](ABC128/A.py) |
| [ABC128 B](ABC128/B.md) | Guidebook | 2つの基準で並べる | [B.py](ABC128/B.py) |
| [ABC128 C](ABC128/C.md) | Switches | bit全探索 | [C.py](ABC128/C.py) |
| [ABC128 D](ABC128/D.md) | equeue | 左右から取る個数を全部試す | [D.py](ABC128/D.py) |
| [ABC128 E](ABC128/E.md) | Roadwork | 近い順に決める | [E.py](ABC128/E.py) |
| [ABC128 F](ABC128/F.md) | Frog Jump | 差に注目した全探索 | [F.py](ABC128/F.py) |
| [ABC129 A](ABC129/A.md) | Airplane | 一番長いものを除く | [A.py](ABC129/A.py) |
| [ABC129 B](ABC129/B.md) | Balance | 境目を全部試す | [B.py](ABC129/B.py) |
| [ABC129 C](ABC129/C.md) | Typical Stairs | 階段のDP | [C.py](ABC129/C.py) |
| [ABC129 D](ABC129/D.md) | Lamp | 4方向の累積 | [D.py](ABC129/D.py) |
| [ABC129 E](ABC129/E.md) | Sum Equals Xor | 桁DP | [E.py](ABC129/E.py) |
| [ABC129 F](ABC129/F.md) | Takahashi's Basics in Education and Learning | 行列のべき乗 | [F.py](ABC129/F.py) |
| [ABC130 A](ABC130/A.md) | Rounding | 未満か以上か | [A.py](ABC130/A.py) |
| [ABC130 B](ABC130/B.md) | Bounding | 場所を順に計算する | [B.py](ABC130/B.py) |
| [ABC130 C](ABC130/C.md) | Rectangle Cutting | 長方形の中心 | [C.py](ABC130/C.py) |
| [ABC130 D](ABC130/D.md) | Enough Array | しゃくとり法 | [D.py](ABC130/D.py) |
| [ABC130 E](ABC130/E.md) | Common Subsequence | 二次元DP | [E.py](ABC130/E.py) |
| [ABC130 F](ABC130/F.md) | Minimum Bounding Box | 候補の時刻だけ調べる | [F.py](ABC130/F.py) |

## ABC131～140

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC131 A](ABC131/A.md) | Security | となり同士をくらべる | [A.py](ABC131/A.py) |
| [ABC131 B](ABC131/B.md) | Bite Eating | 0 に一番近いものを食べる | [B.py](ABC131/B.py) |
| [ABC131 C](ABC131/C.md) | Anti-Division | 包除原理 | [C.py](ABC131/C.py) |
| [ABC131 D](ABC131/D.md) | Megalomania | 〆切の早い順 | [D.py](ABC131/D.py) |
| [ABC131 E](ABC131/E.md) | Friendships | 星の形から辺を足す | [E.py](ABC131/E.py) |
| [ABC131 F](ABC131/F.md) | Must Be Rectangular! | x と y をつなぐ | [F.py](ABC131/F.py) |
| [ABC132 A](ABC132/A.md) | Fifty-Fifty | 並べ替えて2つずつか見る | [A.py](ABC132/A.py) |
| [ABC132 B](ABC132/B.md) | Ordinary Number | 3つの真ん中か | [B.py](ABC132/B.py) |
| [ABC132 C](ABC132/C.md) | Divide the Problems | 真ん中の2つ | [C.py](ABC132/C.py) |
| [ABC132 D](ABC132/D.md) | Blue and Red Balls | 仕切りの考え方 | [D.py](ABC132/D.py) |
| [ABC132 E](ABC132/E.md) | Hopscotch Addict | 状態を増やしたBFS | [E.py](ABC132/E.py) |
| [ABC132 F](ABC132/F.md) | Small Products | 商が同じものをまとめるDP | [F.py](ABC132/F.py) |
| [ABC133 A](ABC133/A.md) | T or T | 安い方 | [A.py](ABC133/A.py) |
| [ABC133 B](ABC133/B.md) | Good Distance | 2乗のまま平方数か調べる | [B.py](ABC133/B.py) |
| [ABC133 C](ABC133/C.md) | Remainder Minimization 2019 | 余りの周期 | [C.py](ABC133/C.py) |
| [ABC133 D](ABC133/D.md) | Rain Flows into Dams | 足し引きで1つを求める | [D.py](ABC133/D.py) |
| [ABC133 E](ABC133/E.md) | Virus Tree 2 | 根から順に塗る | [E.py](ABC133/E.py) |
| [ABC133 F](ABC133/F.md) | Colorful Tree | 根からの距離に分けて、まとめて答える | [F.py](ABC133/F.py) |
| [ABC134 A](ABC134/A.md) | Dodecagon | 式の通りに計算する | [A.py](ABC134/A.py) |
| [ABC134 B](ABC134/B.md) | Golden Apple | 1人で見られる本数で割る | [B.py](ABC134/B.py) |
| [ABC134 C](ABC134/C.md) | Exception Handling | 1番目と2番目 | [C.py](ABC134/C.py) |
| [ABC134 D](ABC134/D.md) | Preparing Boxes | 大きい方から決める | [D.py](ABC134/D.py) |
| [ABC134 E](ABC134/E.md) | Sequence Decomposing | 貪欲法 + 二分探索 | [E.py](ABC134/E.py) |
| [ABC134 F](ABC134/F.md) | Permutation Oddness | 箱を後から決めるDP | [F.py](ABC134/F.py) |
| [ABC135 A](ABC135/A.md) | Harmony | ちょうど真ん中 | [A.py](ABC135/A.py) |
| [ABC135 B](ABC135/B.md) | 0 or 1 Swap | 場所の違う個数を数える | [B.py](ABC135/B.py) |
| [ABC135 C](ABC135/C.md) | City Savers | 貪欲法 | [C.py](ABC135/C.py) |
| [ABC135 D](ABC135/D.md) | Digits Parade | 余りの桁DP | [D.py](ABC135/D.py) |
| [ABC135 E](ABC135/E.md) | Golf | 場合分けと対称性 | [E.py](ABC135/E.py) |
| [ABC135 F](ABC135/F.md) | Strings of Eternity | KMP法 + 輪の上の最長 | [F.py](ABC135/F.py) |
| [ABC136 A](ABC136/A.md) | Transfer | 入る分だけ移す | [A.py](ABC136/A.py) |
| [ABC136 B](ABC136/B.md) | Uneven Numbers | 桁数を文字列の長さで調べる | [B.py](ABC136/B.py) |
| [ABC136 C](ABC136/C.md) | Build Stairs | 貪欲法 | [C.py](ABC136/C.py) |
| [ABC136 D](ABC136/D.md) | Gathering Children | R と L の境目 | [D.py](ABC136/D.py) |
| [ABC136 E](ABC136/E.md) | Max GCD | 約数を全部試す | [E.py](ABC136/E.py) |
| [ABC136 F](ABC136/F.md) | Enclosed Points | 含まれない場合を引く | [F.py](ABC136/F.py) |
| [ABC137 A](ABC137/A.md) | +-x | 3つの中の最大 | [A.py](ABC137/A.py) |
| [ABC137 B](ABC137/B.md) | One Clue | 左右に K−1 個ずつ | [B.py](ABC137/B.py) |
| [ABC137 C](ABC137/C.md) | Green Bin | 並べ替えてそろえる | [C.py](ABC137/C.py) |
| [ABC137 D](ABC137/D.md) | Summer Vacation | 後ろの日から考える | [D.py](ABC137/D.py) |
| [ABC137 E](ABC137/E.md) | Coins Respawn | ベルマン・フォード法 | [E.py](ABC137/E.py) |
| [ABC137 F](ABC137/F.md) | Polynomial Construction | フェルマーの小定理 | [F.py](ABC137/F.py) |
| [ABC138 A](ABC138/A.md) | Red or Not | 条件で出力を変える | [A.py](ABC138/A.py) |
| [ABC138 B](ABC138/B.md) | Resistors in Parallel | 逆数を足して逆数にする | [B.py](ABC138/B.py) |
| [ABC138 C](ABC138/C.md) | Alchemist | 小さい順に合成 | [C.py](ABC138/C.py) |
| [ABC138 D](ABC138/D.md) | Ki | 木の累積和 | [D.py](ABC138/D.py) |
| [ABC138 E](ABC138/E.md) | Strings of Impurity | 二分探索で次の文字を探す | [E.py](ABC138/E.py) |
| [ABC138 F](ABC138/F.md) | Coincidence | 2進数の条件に言い換える桁DP | [F.py](ABC138/F.py) |
| [ABC139 A](ABC139/A.md) | Tenki | 同じ場所の文字をくらべる | [A.py](ABC139/A.py) |
| [ABC139 B](ABC139/B.md) | Power Socket | 1つで A−1 口ずつ増える | [B.py](ABC139/B.py) |
| [ABC139 C](ABC139/C.md) | Lower | 連続の長さ | [C.py](ABC139/C.py) |
| [ABC139 D](ABC139/D.md) | ModSum | 余りの最大 | [D.py](ABC139/D.py) |
| [ABC139 E](ABC139/E.md) | League | 変わった所だけ調べるシミュレーション | [E.py](ABC139/E.py) |
| [ABC139 F](ABC139/F.md) | Engines | 角度順の区間 | [F.py](ABC139/F.py) |
| [ABC140 A](ABC140/A.md) | Password | 選び方の数を掛ける | [A.py](ABC140/A.py) |
| [ABC140 B](ABC140/B.md) | Buffet | 続けて食べたかを調べる | [B.py](ABC140/B.py) |
| [ABC140 C](ABC140/C.md) | Maximal Value | 両方の条件の小さい方 | [C.py](ABC140/C.py) |
| [ABC140 D](ABC140/D.md) | Face Produces Unhappiness | 境目を減らす | [D.py](ABC140/D.py) |
| [ABC140 E](ABC140/E.md) | Second Sum | 大小の順に消す連結リスト | [E.py](ABC140/E.py) |
| [ABC140 F](ABC140/F.md) | Many Slimes | 大きい順の貪欲法 | [F.py](ABC140/F.py) |

## ABC141～150

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC141 A](ABC141/A.md) | Weather Prediction | 次のものを表から引く | [A.py](ABC141/A.py) |
| [ABC141 B](ABC141/B.md) | Tap Dance | 奇数番目と偶数番目に分ける | [B.py](ABC141/B.py) |
| [ABC141 C](ABC141/C.md) | Attack Survival | 正解数を数える | [C.py](ABC141/C.py) |
| [ABC141 D](ABC141/D.md) | Powerful Discount Tickets | 優先度付きキュー | [D.py](ABC141/D.py) |
| [ABC141 E](ABC141/E.md) | Who Says a Pun? | 長さで二分探索 | [E.py](ABC141/E.py) |
| [ABC141 F](ABC141/F.md) | Xor Sum 3 | XORの基底 | [F.py](ABC141/F.py) |
| [ABC142 A](ABC142/A.md) | Odds of Oddness | 奇数の個数の割合 | [A.py](ABC142/A.py) |
| [ABC142 B](ABC142/B.md) | Roller Coaster | 条件に合う人数 | [B.py](ABC142/B.py) |
| [ABC142 C](ABC142/C.md) | Go to School | 逆に並べる | [C.py](ABC142/C.py) |
| [ABC142 D](ABC142/D.md) | Disjoint Set of Common Divisors | 素因数の種類 | [D.py](ABC142/D.py) |
| [ABC142 E](ABC142/E.md) | Get Everything | ビットDP | [E.py](ABC142/E.py) |
| [ABC142 F](ABC142/F.md) | Pure | 最も短い閉路 | [F.py](ABC142/F.py) |
| [ABC143 A](ABC143/A.md) | Curtain | 隠れない部分 | [A.py](ABC143/A.py) |
| [ABC143 B](ABC143/B.md) | TAKOYAKI FESTIVAL 2019 | 2つの組を全部足す | [B.py](ABC143/B.py) |
| [ABC143 C](ABC143/C.md) | Slimes | 隣との違いを数える | [C.py](ABC143/C.py) |
| [ABC143 D](ABC143/D.md) | Triangles | 2つの位置を動かす | [D.py](ABC143/D.py) |
| [ABC143 E](ABC143/E.md) | Travel by Car | ワーシャル・フロイド法を2回 | [E.py](ABC143/E.py) |
| [ABC143 F](ABC143/F.md) | Distinct Numbers | 逆に考える | [F.py](ABC143/F.py) |
| [ABC144 A](ABC144/A.md) | 9x9 | 範囲の確認 | [A.py](ABC144/A.py) |
| [ABC144 B](ABC144/B.md) | 81 | 九九を全部試す | [B.py](ABC144/B.py) |
| [ABC144 C](ABC144/C.md) | Walk on Multiplication Table | 約数の組 | [C.py](ABC144/C.py) |
| [ABC144 D](ABC144/D.md) | Water Bottle | 図形と三角関数 | [D.py](ABC144/D.py) |
| [ABC144 E](ABC144/E.md) | Gluttony | 答えで二分探索 | [E.py](ABC144/E.py) |
| [ABC144 F](ABC144/F.md) | Fork in the Road | 期待値と、訪れる確率 | [F.py](ABC144/F.py) |
| [ABC145 A](ABC145/A.md) | Circle | 面積は半径の2乗 | [A.py](ABC145/A.py) |
| [ABC145 B](ABC145/B.md) | Echo | 前半と後半をくらべる | [B.py](ABC145/B.py) |
| [ABC145 C](ABC145/C.md) | Average Length | 平均は「ペアごと」に考える | [C.py](ABC145/C.py) |
| [ABC145 D](ABC145/D.md) | Knight | 移動の種類ごとの回数 | [D.py](ABC145/D.py) |
| [ABC145 E](ABC145/E.md) | All-you-can-eat | 最後の1つを特別扱いするナップサック | [E.py](ABC145/E.py) |
| [ABC145 F](ABC145/F.md) | Laminate | 取り除く列を選ぶDP | [F.py](ABC145/F.py) |
| [ABC146 A](ABC146/A.md) | Can't Wait for Holiday | 表の場所から計算する | [A.py](ABC146/A.py) |
| [ABC146 B](ABC146/B.md) | ROT N | 26 で割った余り | [B.py](ABC146/B.py) |
| [ABC146 C](ABC146/C.md) | Buy an Integer | 値段で二分探索 | [C.py](ABC146/C.py) |
| [ABC146 D](ABC146/D.md) | Coloring Edges on Tree | 木の辺の塗り分け | [D.py](ABC146/D.py) |
| [ABC146 E](ABC146/E.md) | Rem of Sum is Num | 式を変形して辞書で数える | [E.py](ABC146/E.py) |
| [ABC146 F](ABC146/F.md) | Sugoroku | ゴールから逆に進む | [F.py](ABC146/F.py) |
| [ABC147 A](ABC147/A.md) | Blackjack | 合計で分ける | [A.py](ABC147/A.py) |
| [ABC147 B](ABC147/B.md) | Palindrome-philia | 前と後ろの組をくらべる | [B.py](ABC147/B.py) |
| [ABC147 C](ABC147/C.md) | HonestOrUnkind2 | bit全探索で証言を確かめる | [C.py](ABC147/C.py) |
| [ABC147 D](ABC147/D.md) | Xor Sum 4 | 桁ごとに考える | [D.py](ABC147/D.py) |
| [ABC147 E](ABC147/E.md) | Balanced Path | ビットセットのDP | [E.py](ABC147/E.py) |
| [ABC147 F](ABC147/F.md) | Sum Difference | 区間の和集合 | [F.py](ABC147/F.py) |
| [ABC148 A](ABC148/A.md) | Round One | 残りの1つ | [A.py](ABC148/A.py) |
| [ABC148 B](ABC148/B.md) | Strings with the Same Length | 交互につなげる | [B.py](ABC148/B.py) |
| [ABC148 C](ABC148/C.md) | Snack | 最小公倍数 | [C.py](ABC148/C.py) |
| [ABC148 D](ABC148/D.md) | Brick Break | 順番に探す | [D.py](ABC148/D.py) |
| [ABC148 E](ABC148/E.md) | Double Factorial | 5の個数を数える | [E.py](ABC148/E.py) |
| [ABC148 F](ABC148/F.md) | Playing Tag on Tree | 逃げ切れる一番遠い場所 | [F.py](ABC148/F.py) |
| [ABC149 A](ABC149/A.md) | Strings | 逆につなげる | [A.py](ABC149/A.py) |
| [ABC149 B](ABC149/B.md) | Greedy Takahashi | まとめて引く | [B.py](ABC149/B.py) |
| [ABC149 C](ABC149/C.md) | Next Prime | 素数を順に試す | [C.py](ABC149/C.py) |
| [ABC149 D](ABC149/D.md) | Prediction and Restriction | K 個おきに分ける | [D.py](ABC149/D.py) |
| [ABC149 E](ABC149/E.md) | Handshake | 上から M 番目を二分探索 | [E.py](ABC149/E.py) |
| [ABC149 F](ABC149/F.md) | Surrounded Nodes | 期待値を辺に分ける | [F.py](ABC149/F.py) |
| [ABC150 A](ABC150/A.md) | 500 Yen Coins | 合計をくらべる | [A.py](ABC150/A.py) |
| [ABC150 B](ABC150/B.md) | Count ABC | 続いた3文字を数える | [B.py](ABC150/B.py) |
| [ABC150 C](ABC150/C.md) | Count Order | 順列を全部並べる | [C.py](ABC150/C.py) |
| [ABC150 D](ABC150/D.md) | Semi Common Multiple | 半分にして最小公倍数 | [D.py](ABC150/D.py) |
| [ABC150 E](ABC150/E.md) | Change a Little Bit | 1つずつの貢献を数える | [E.py](ABC150/E.py) |
| [ABC150 F](ABC150/F.md) | Xor Shift | 隣同士のXORで比べる | [F.py](ABC150/F.py) |

## ABC151～160

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC151 A](ABC151/A.md) | Next Alphabet | 次の文字 | [A.py](ABC151/A.py) |
| [ABC151 B](ABC151/B.md) | Achieve the Goal | 必要な合計から引く | [B.py](ABC151/B.py) |
| [ABC151 C](ABC151/C.md) | Welcome to AtCoder | 問題ごとに状態を持つ | [C.py](ABC151/C.py) |
| [ABC151 D](ABC151/D.md) | Maze Master | 全部のマスからBFS | [D.py](ABC151/D.py) |
| [ABC151 E](ABC151/E.md) | Max-Min Sums | 最大になる回数を数える | [E.py](ABC151/E.py) |
| [ABC151 F](ABC151/F.md) | Enclose All | 候補の中心を全部試す | [F.py](ABC151/F.py) |
| [ABC152 A](ABC152/A.md) | AC or WA | 全部正解か | [A.py](ABC152/A.py) |
| [ABC152 B](ABC152/B.md) | Comparing Strings | 文字列のくり返し | [B.py](ABC152/B.py) |
| [ABC152 C](ABC152/C.md) | Low Elements | 今までの最小 | [C.py](ABC152/C.py) |
| [ABC152 D](ABC152/D.md) | Handstand 2 | 先頭と末尾で分類 | [D.py](ABC152/D.py) |
| [ABC152 E](ABC152/E.md) | Flatten | 最小公倍数と逆元 | [E.py](ABC152/E.py) |
| [ABC152 F](ABC152/F.md) | Tree and Constraints | 包除原理 + ビット | [F.py](ABC152/F.py) |
| [ABC153 A](ABC153/A.md) | Serval vs Monster | 切り上げの割り算 | [A.py](ABC153/A.py) |
| [ABC153 B](ABC153/B.md) | Common Raccoon vs Monster | 全部使った合計 | [B.py](ABC153/B.py) |
| [ABC153 C](ABC153/C.md) | Fennec vs Monster | 大きいものに必殺技 | [C.py](ABC153/C.py) |
| [ABC153 D](ABC153/D.md) | Caracal vs Monster | 半分になる回数 | [D.py](ABC153/D.py) |
| [ABC153 E](ABC153/E.md) | Crested Ibis vs Monster | 個数制限のないナップサック | [E.py](ABC153/E.py) |
| [ABC153 F](ABC153/F.md) | Silver Fox vs Monster | 左から順に倒す | [F.py](ABC153/F.py) |
| [ABC154 A](ABC154/A.md) | Remaining Balls | 同じ方を1減らす | [A.py](ABC154/A.py) |
| [ABC154 B](ABC154/B.md) | I miss you... | 長さだけ使う | [B.py](ABC154/B.py) |
| [ABC154 C](ABC154/C.md) | Distinct or Not | 集合の大きさ | [C.py](ABC154/C.py) |
| [ABC154 D](ABC154/D.md) | Dice in Line | 期待値の合計とスライド | [D.py](ABC154/D.py) |
| [ABC154 E](ABC154/E.md) | Almost Everywhere Zero | 0でない数字を数える桁DP | [E.py](ABC154/E.py) |
| [ABC154 F](ABC154/F.md) | Many Many Paths | 経路の数の公式 | [F.py](ABC154/F.py) |
| [ABC155 A](ABC155/A.md) | Poor | 種類が2つか | [A.py](ABC155/A.py) |
| [ABC155 B](ABC155/B.md) | Papers, Please | 偶数だけ条件を調べる | [B.py](ABC155/B.py) |
| [ABC155 C](ABC155/C.md) | Poll | 一番多いものを全部 | [C.py](ABC155/C.py) |
| [ABC155 D](ABC155/D.md) | Pairs | K 番目を二分探索 | [D.py](ABC155/D.py) |
| [ABC155 E](ABC155/E.md) | Payment | 繰り上がりを状態にするDP | [E.py](ABC155/E.py) |
| [ABC155 F](ABC155/F.md) | Perils in Parallel | 差をとってグラフにする | [F.py](ABC155/F.py) |
| [ABC156 A](ABC156/A.md) | Beginner | 引かれた分を足してもどす | [A.py](ABC156/A.py) |
| [ABC156 B](ABC156/B.md) | Digits | 0 になるまで割る | [B.py](ABC156/B.py) |
| [ABC156 C](ABC156/C.md) | Rally | 全部の場所を試す | [C.py](ABC156/C.py) |
| [ABC156 D](ABC156/D.md) | Bouquet | 大きな n の組み合わせ | [D.py](ABC156/D.py) |
| [ABC156 E](ABC156/E.md) | Roaming | 0人の部屋の数で場合分け | [E.py](ABC156/E.py) |
| [ABC156 F](ABC156/F.md) | Modularness | 余りが戻る回数を数える | [F.py](ABC156/F.py) |
| [ABC157 A](ABC157/A.md) | Duplex Printing | 2ページで1枚 | [A.py](ABC157/A.py) |
| [ABC157 B](ABC157/B.md) | Bingo | 8本の列を全部調べる | [B.py](ABC157/B.py) |
| [ABC157 C](ABC157/C.md) | Guess The Number | 全部試す | [C.py](ABC157/C.py) |
| [ABC157 D](ABC157/D.md) | Friend Suggestions | グループの人数から引く | [D.py](ABC157/D.py) |
| [ABC157 E](ABC157/E.md) | Simple String Queries | 文字の種類を持つセグメント木 | [E.py](ABC157/E.py) |
| [ABC157 F](ABC157/F.md) | Yakiniku Optimization Problem | 時間で二分探索 + 円の交点 | [F.py](ABC157/F.py) |
| [ABC158 A](ABC158/A.md) | Station and Bus | 両方の文字があるか | [A.py](ABC158/A.py) |
| [ABC158 B](ABC158/B.md) | Count Balls | くり返しは商と余り | [B.py](ABC158/B.py) |
| [ABC158 C](ABC158/C.md) | Tax Increase | 価格を全部試す | [C.py](ABC158/C.py) |
| [ABC158 D](ABC158/D.md) | String Formation | 反転したことを覚えておく | [D.py](ABC158/D.py) |
| [ABC158 E](ABC158/E.md) | Divisible Substring | 後ろからの余り | [E.py](ABC158/E.py) |
| [ABC158 F](ABC158/F.md) | Removing Robots | 右から決めるDP | [F.py](ABC158/F.py) |
| [ABC159 A](ABC159/A.md) | The Number of Even Pairs | 偶数同士か奇数同士 | [A.py](ABC159/A.py) |
| [ABC159 B](ABC159/B.md) | String Palindrome | 3つの回文を調べる | [B.py](ABC159/B.py) |
| [ABC159 C](ABC159/C.md) | Maximum Volume | 立方体が最大 | [C.py](ABC159/C.py) |
| [ABC159 D](ABC159/D.md) | Banned K | 1つ除いた影響だけ計算する | [D.py](ABC159/D.py) |
| [ABC159 E](ABC159/E.md) | Dividing Chocolate | 横の切り方を全部試す | [E.py](ABC159/E.py) |
| [ABC159 F](ABC159/F.md) | Knapsack for All Segments | 左端の選び方をかけるDP | [F.py](ABC159/F.py) |
| [ABC160 A](ABC160/A.md) | Coffee | 決まった場所をくらべる | [A.py](ABC160/A.py) |
| [ABC160 B](ABC160/B.md) | Golden Coins | 大きい硬貨から使う | [B.py](ABC160/B.py) |
| [ABC160 C](ABC160/C.md) | Traveling Salesman around Lake | 一番長いすき間を避ける | [C.py](ABC160/C.py) |
| [ABC160 D](ABC160/D.md) | Line++ | 近道を使うか使わないか | [D.py](ABC160/D.py) |
| [ABC160 E](ABC160/E.md) | Red and Green Apples | 必要な分だけ候補にする | [E.py](ABC160/E.py) |
| [ABC160 F](ABC160/F.md) | Distributing Integers | 全部の頂点を根にする（全方位木DP） | [F.py](ABC160/F.py) |

## ABC161～170

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC161 A](ABC161/A.md) | ABC Swap | 順に入れかえる | [A.py](ABC161/A.py) |
| [ABC161 B](ABC161/B.md) | Popular Vote | 割り算を掛け算に直す | [B.py](ABC161/B.py) |
| [ABC161 C](ABC161/C.md) | Replacing Integer | 余りと反対側 | [C.py](ABC161/C.py) |
| [ABC161 D](ABC161/D.md) | Lunlun Number | 小さい順に作る | [D.py](ABC161/D.py) |
| [ABC161 E](ABC161/E.md) | Yutori | 早い予定と遅い予定をくらべる | [E.py](ABC161/E.py) |
| [ABC161 F](ABC161/F.md) | Division or Subtraction | 約数で場合分け | [F.py](ABC161/F.py) |
| [ABC162 A](ABC162/A.md) | Lucky 7 | 7 が含まれるか | [A.py](ABC162/A.py) |
| [ABC162 B](ABC162/B.md) | FizzBuzz Sum | 3 でも 5 でも割れない数だけ足す | [B.py](ABC162/B.py) |
| [ABC162 C](ABC162/C.md) | Sum of gcd of Tuples (Easy) | 3重ループ | [C.py](ABC162/C.py) |
| [ABC162 D](ABC162/D.md) | RGB Triplets | 全部から、だめなものを引く | [D.py](ABC162/D.py) |
| [ABC162 E](ABC162/E.md) | Sum of gcd of Tuples (Hard) | 大きい公約数から決める | [E.py](ABC162/E.py) |
| [ABC162 F](ABC162/F.md) | Select Half | 休みの余裕が少ないDP | [F.py](ABC162/F.py) |
| [ABC163 A](ABC163/A.md) | Circle Pond | 円周の式 | [A.py](ABC163/A.py) |
| [ABC163 B](ABC163/B.md) | Homework | 残りの日数 | [B.py](ABC163/B.py) |
| [ABC163 C](ABC163/C.md) | management | 回数を数える | [C.py](ABC163/C.py) |
| [ABC163 D](ABC163/D.md) | Sum of Large Numbers | 最小から最大まで全部できる | [D.py](ABC163/D.py) |
| [ABC163 E](ABC163/E.md) | Active Infants | 大きい順に端へ置くDP | [E.py](ABC163/E.py) |
| [ABC163 F](ABC163/F.md) | path pass i | その色を消したときのかたまり | [F.py](ABC163/F.py) |
| [ABC164 A](ABC164/A.md) | Sheep and Wolves | 大小をくらべる | [A.py](ABC164/A.py) |
| [ABC164 B](ABC164/B.md) | Battle | 倒すまでの回数をくらべる | [B.py](ABC164/B.py) |
| [ABC164 C](ABC164/C.md) | gacha | 種類を数える | [C.py](ABC164/C.py) |
| [ABC164 D](ABC164/D.md) | Multiple of 2019 | 後ろからの余り | [D.py](ABC164/D.py) |
| [ABC164 E](ABC164/E.md) | Two Currencies | 銀貨の枚数を状態にする | [E.py](ABC164/E.py) |
| [ABC164 F](ABC164/F.md) | I hate Matrix Construction | 桁ごとに行列を作る | [F.py](ABC164/F.py) |
| [ABC165 A](ABC165/A.md) | We Love Golf | 範囲に倍数があるか | [A.py](ABC165/A.py) |
| [ABC165 B](ABC165/B.md) | 1% | 1年ずつ増やす | [B.py](ABC165/B.py) |
| [ABC165 C](ABC165/C.md) | Many Requirements | 全部の数列を試す | [C.py](ABC165/C.py) |
| [ABC165 D](ABC165/D.md) | Floor Function | 式を簡単にする | [D.py](ABC165/D.py) |
| [ABC165 E](ABC165/E.md) | Rotation Matching | 差が全部違う組を作る | [E.py](ABC165/E.py) |
| [ABC165 F](ABC165/F.md) | LIS on Tree | 木の上のLIS（元に戻す） | [F.py](ABC165/F.py) |
| [ABC166 A](ABC166/A.md) | A?C | もう片方を出力する | [A.py](ABC166/A.py) |
| [ABC166 B](ABC166/B.md) | Trick or Treat | 持っている人を集合に入れる | [B.py](ABC166/B.py) |
| [ABC166 C](ABC166/C.md) | Peaks | 隣と全部くらべる | [C.py](ABC166/C.py) |
| [ABC166 D](ABC166/D.md) | I hate Factorization | 小さい範囲を全部試す | [D.py](ABC166/D.py) |
| [ABC166 E](ABC166/E.md) | This Message Will Self-Destruct in 5s | 式を左右に分ける | [E.py](ABC166/E.py) |
| [ABC166 F](ABC166/F.md) | Three Variables Game | 1つ先まで見る | [F.py](ABC166/F.py) |
| [ABC167 A](ABC167/A.md) | Registration | 最後の1文字を除いてくらべる | [A.py](ABC167/A.py) |
| [ABC167 B](ABC167/B.md) | Easy Linear Programming | 大きいカードから取る | [B.py](ABC167/B.py) |
| [ABC167 C](ABC167/C.md) | Skill Up | 買う本を全部試す | [C.py](ABC167/C.py) |
| [ABC167 D](ABC167/D.md) | Teleporter | 周期を見つける | [D.py](ABC167/D.py) |
| [ABC167 E](ABC167/E.md) | Colorful Blocks | 同じ色の境目の数で分ける | [E.py](ABC167/E.py) |
| [ABC167 F](ABC167/F.md) | Bracket Sequencing | 高さで並べ替える | [F.py](ABC167/F.py) |
| [ABC168 A](ABC168/A.md) | ∴ (Therefore) | 一の位で分ける | [A.py](ABC168/A.py) |
| [ABC168 B](ABC168/B.md) | ... (Triple Dots) | 長いときだけ切る | [B.py](ABC168/B.py) |
| [ABC168 C](ABC168/C.md) | : (Colon) | 針の先の座標 | [C.py](ABC168/C.py) |
| [ABC168 D](ABC168/D.md) | .. (Double Dots) | BFSで来た方向を記録 | [D.py](ABC168/D.py) |
| [ABC168 E](ABC168/E.md) | ∙ (Bullet) | 傾きで分類する | [E.py](ABC168/E.py) |
| [ABC168 F](ABC168/F.md) | . (Single Dot) | 座標圧縮 + BFS | [F.py](ABC168/F.py) |
| [ABC169 A](ABC169/A.md) | Multiplication 1 | 掛け算 | [A.py](ABC169/A.py) |
| [ABC169 B](ABC169/B.md) | Multiplication 2 | 0 を先に、大きくなったら止める | [B.py](ABC169/B.py) |
| [ABC169 C](ABC169/C.md) | Multiplication 3 | 整数に直して計算 | [C.py](ABC169/C.py) |
| [ABC169 D](ABC169/D.md) | Div Game | 素因数の個数を小さい順に使う | [D.py](ABC169/D.py) |
| [ABC169 E](ABC169/E.md) | Count Median | 最小と最大の間は全部できる | [E.py](ABC169/E.py) |
| [ABC169 F](ABC169/F.md) | Knapsack for All Subsets | 3通りの選び方のDP | [F.py](ABC169/F.py) |
| [ABC170 A](ABC170/A.md) | Five Variables | 合計の差 | [A.py](ABC170/A.py) |
| [ABC170 B](ABC170/B.md) | Crane and Turtle | 個数を全部試す | [B.py](ABC170/B.py) |
| [ABC170 C](ABC170/C.md) | Forbidden List | 近い順に調べる | [C.py](ABC170/C.py) |
| [ABC170 D](ABC170/D.md) | Not Divisible | 倍数に印を付ける | [D.py](ABC170/D.py) |
| [ABC170 E](ABC170/E.md) | Smart Infants | 削除を後回しにするヒープ | [E.py](ABC170/E.py) |
| [ABC170 F](ABC170/F.md) | Pond Skater | 途中で止まるBFS | [F.py](ABC170/F.py) |

## ABC171～180

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC171 A](ABC171/A.md) | αlphabet | 大文字か小文字か | [A.py](ABC171/A.py) |
| [ABC171 B](ABC171/B.md) | Mix Juice | 安い順に K 個 | [B.py](ABC171/B.py) |
| [ABC171 C](ABC171/C.md) | One Quadrillion and One Dalmatians | 26進数のようなもの | [C.py](ABC171/C.py) |
| [ABC171 D](ABC171/D.md) | Replacing | 個数で管理する | [D.py](ABC171/D.py) |
| [ABC171 E](ABC171/E.md) | Red Scarf | XORの打ち消し | [E.py](ABC171/E.py) |
| [ABC171 F](ABC171/F.md) | Strivore | 文字の中身は関係ない | [F.py](ABC171/F.py) |
| [ABC172 A](ABC172/A.md) | Calc | 式の通りに計算する | [A.py](ABC172/A.py) |
| [ABC172 B](ABC172/B.md) | Minor Change | 違う場所を数える | [B.py](ABC172/B.py) |
| [ABC172 C](ABC172/C.md) | Tsundoku | 片方の冊数を決める | [C.py](ABC172/C.py) |
| [ABC172 D](ABC172/D.md) | Sum of Divisors | 足す順番を入れ替える | [D.py](ABC172/D.py) |
| [ABC172 E](ABC172/E.md) | NEQ | 包除原理 | [E.py](ABC172/E.py) |
| [ABC172 F](ABC172/F.md) | Unfair Nim | 和とXORから2つの数を作る | [F.py](ABC172/F.py) |
| [ABC173 A](ABC173/A.md) | Payment | おつり | [A.py](ABC173/A.py) |
| [ABC173 B](ABC173/B.md) | Judge Status Summary | 種類ごとに数えて、形をそろえる | [B.py](ABC173/B.py) |
| [ABC173 C](ABC173/C.md) | H and V | 行と列をbit全探索 | [C.py](ABC173/C.py) |
| [ABC173 D](ABC173/D.md) | Chat in a Circle | 貪欲法 | [D.py](ABC173/D.py) |
| [ABC173 E](ABC173/E.md) | Multiplication 4 | 2つずつ組にして選ぶ | [E.py](ABC173/E.py) |
| [ABC173 F](ABC173/F.md) | Intervals on Tree | 木は「頂点 − 辺」 | [F.py](ABC173/F.py) |
| [ABC174 A](ABC174/A.md) | Air Conditioner | 30 度以上か | [A.py](ABC174/A.py) |
| [ABC174 B](ABC174/B.md) | Distance | 2乗のままくらべる | [B.py](ABC174/B.py) |
| [ABC174 C](ABC174/C.md) | Repsept | 余りだけを計算する | [C.py](ABC174/C.py) |
| [ABC174 D](ABC174/D.md) | Alter Altar | 最終形から考える | [D.py](ABC174/D.py) |
| [ABC174 E](ABC174/E.md) | Logs | 答えで二分探索 | [E.py](ABC174/E.py) |
| [ABC174 F](ABC174/F.md) | Range Set Query | 右端の順に並べる + BIT | [F.py](ABC174/F.py) |
| [ABC175 A](ABC175/A.md) | Rainy Season | 続く R の最大 | [A.py](ABC175/A.py) |
| [ABC175 B](ABC175/B.md) | Making Triangle | 3本の組を全部試す | [B.py](ABC175/B.py) |
| [ABC175 C](ABC175/C.md) | Walking Takahashi | 0に近づいて、残りは偶奇 | [C.py](ABC175/C.py) |
| [ABC175 D](ABC175/D.md) | Moving Piece | ループ（周期）を利用する | [D.py](ABC175/D.py) |
| [ABC175 E](ABC175/E.md) | Picking Goods | 行ごとの個数を持つDP | [E.py](ABC175/E.py) |
| [ABC175 F](ABC175/F.md) | Making Palindrome | 余った文字列を状態にする | [F.py](ABC175/F.py) |
| [ABC176 A](ABC176/A.md) | Takoyaki | 回数は切り上げ | [A.py](ABC176/A.py) |
| [ABC176 B](ABC176/B.md) | Multiple of 9 | 各桁の和を使う | [B.py](ABC176/B.py) |
| [ABC176 C](ABC176/C.md) | Step | 前までの最大に合わせる | [C.py](ABC176/C.py) |
| [ABC176 D](ABC176/D.md) | Wizard in Maze | 0-1 BFS | [D.py](ABC176/D.py) |
| [ABC176 E](ABC176/E.md) | Bomber | 最大の行と列の組 | [E.py](ABC176/E.py) |
| [ABC176 F](ABC176/F.md) | Brave CHAIN | 変わる所だけ更新するDP | [F.py](ABC176/F.py) |
| [ABC177 A](ABC177/A.md) | Don't be late | 進める距離とくらべる | [A.py](ABC177/A.py) |
| [ABC177 B](ABC177/B.md) | Substring | 重ねる場所を全部試す | [B.py](ABC177/B.py) |
| [ABC177 C](ABC177/C.md) | Sum of product of pairs | 累積の和を使う | [C.py](ABC177/C.py) |
| [ABC177 D](ABC177/D.md) | Friends | Union-Find | [D.py](ABC177/D.py) |
| [ABC177 E](ABC177/E.md) | Coprime | 素数ごとに倍数を数える | [E.py](ABC177/E.py) |
| [ABC177 F](ABC177/F.md) | I hate Shortest Path Problem | まとまりを右へ押す | [F.py](ABC177/F.py) |
| [ABC178 A](ABC178/A.md) | Not | 0 と 1 を入れかえる | [A.py](ABC178/A.py) |
| [ABC178 B](ABC178/B.md) | Product Max | はしだけを調べる | [B.py](ABC178/B.py) |
| [ABC178 C](ABC178/C.md) | Ubiquity | 包除原理 | [C.py](ABC178/C.py) |
| [ABC178 D](ABC178/D.md) | Redistribution | DP + 累積和 | [D.py](ABC178/D.py) |
| [ABC178 E](ABC178/E.md) | Dist Max | x+y と x−y | [E.py](ABC178/E.py) |
| [ABC178 F](ABC178/F.md) | Contrast | ずらして重なりを避ける | [F.py](ABC178/F.py) |
| [ABC179 A](ABC179/A.md) | Plural Form | 最後の文字で分ける | [A.py](ABC179/A.py) |
| [ABC179 B](ABC179/B.md) | Go to Jail | 続いた回数を数える | [B.py](ABC179/B.py) |
| [ABC179 C](ABC179/C.md) | A x B + C | 積の組を数える | [C.py](ABC179/C.py) |
| [ABC179 D](ABC179/D.md) | Leaping Tak | DP + 累積和 | [D.py](ABC179/D.py) |
| [ABC179 E](ABC179/E.md) | Sequence Sum | ループ（周期）を見つける | [E.py](ABC179/E.py) |
| [ABC179 F](ABC179/F.md) | Simplified Reversi | 境界を覚える | [F.py](ABC179/F.py) |
| [ABC180 A](ABC180/A.md) | box | 引いて足す | [A.py](ABC180/A.py) |
| [ABC180 B](ABC180/B.md) | Various distances | 3つの距離 | [B.py](ABC180/B.py) |
| [ABC180 C](ABC180/C.md) | Cream puff | 約数を全部求める | [C.py](ABC180/C.py) |
| [ABC180 D](ABC180/D.md) | Takahashi Unevolved | 掛け算は最初だけ | [D.py](ABC180/D.py) |
| [ABC180 E](ABC180/E.md) | Traveling Salesman among Aerial Cities | 巡回セールスマン問題 | [E.py](ABC180/E.py) |
| [ABC180 F](ABC180/F.md) | Unbranched | 次数2以下は道か輪 | [F.py](ABC180/F.py) |

## ABC181～190

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC181 A](ABC181/A.md) | Heavy Rotation | 偶数か奇数か | [A.py](ABC181/A.py) |
| [ABC181 B](ABC181/B.md) | Trapezoid Sum | 等差数列の和 | [B.py](ABC181/B.py) |
| [ABC181 C](ABC181/C.md) | Collinearity | 3点を全部試す | [C.py](ABC181/C.py) |
| [ABC181 D](ABC181/D.md) | Hachi | 8の倍数は下3桁 | [D.py](ABC181/D.py) |
| [ABC181 E](ABC181/E.md) | Transformable Teacher | 前と後ろの累積和 | [E.py](ABC181/E.py) |
| [ABC181 F](ABC181/F.md) | Silver Woods | すき間の狭い順につなぐ | [F.py](ABC181/F.py) |
| [ABC182 A](ABC182/A.md) | twiblr | 上限から引く | [A.py](ABC182/A.py) |
| [ABC182 B](ABC182/B.md) | Almost GCD | 割る数を全部試す | [B.py](ABC182/B.py) |
| [ABC182 C](ABC182/C.md) | To 3 | 消す桁を全部試す | [C.py](ABC182/C.py) |
| [ABC182 D](ABC182/D.md) | Wandering | 累積和の累積 | [D.py](ABC182/D.py) |
| [ABC182 E](ABC182/E.md) | Akari | 4方向に光を流す | [E.py](ABC182/E.py) |
| [ABC182 F](ABC182/F.md) | Valid payments | 小さい硬貨から決める | [F.py](ABC182/F.py) |
| [ABC183 A](ABC183/A.md) | ReLU | 0 とくらべて大きい方 | [A.py](ABC183/A.py) |
| [ABC183 B](ABC183/B.md) | Billiards | 折り返して直線にする | [B.py](ABC183/B.py) |
| [ABC183 C](ABC183/C.md) | Travel | 順番を全部試す | [C.py](ABC183/C.py) |
| [ABC183 D](ABC183/D.md) | Water Heater | いもす法 | [D.py](ABC183/D.py) |
| [ABC183 E](ABC183/E.md) | Queen on Grid | 3方向の累積和 | [E.py](ABC183/E.py) |
| [ABC183 F](ABC183/F.md) | Confluence | 小さい方を大きい方へ | [F.py](ABC183/F.py) |
| [ABC184 A](ABC184/A.md) | Determinant | 式の通りに計算する | [A.py](ABC184/A.py) |
| [ABC184 B](ABC184/B.md) | Quizzes | 0 より減らない点数 | [B.py](ABC184/B.py) |
| [ABC184 C](ABC184/C.md) | Super Ryuma | 答えは最大3手 | [C.py](ABC184/C.py) |
| [ABC184 D](ABC184/D.md) | increment of coins | 期待値のDP | [D.py](ABC184/D.py) |
| [ABC184 E](ABC184/E.md) | Third Avenue | テレポートは1回だけ | [E.py](ABC184/E.py) |
| [ABC184 F](ABC184/F.md) | Programming Contest | 半分全列挙 | [F.py](ABC184/F.py) |
| [ABC185 A](ABC185/A.md) | ABC Preparation | 一番少ないもので決まる | [A.py](ABC185/A.py) |
| [ABC185 B](ABC185/B.md) | Smartphone Addiction | できごとの間をまとめて計算する | [B.py](ABC185/B.py) |
| [ABC185 C](ABC185/C.md) | Duodecim Ferra | 切る場所を選ぶ | [C.py](ABC185/C.py) |
| [ABC185 D](ABC185/D.md) | Stamp | 一番狭いすき間に合わせる | [D.py](ABC185/D.py) |
| [ABC185 E](ABC185/E.md) | Sequence Matching | 編集距離 | [E.py](ABC185/E.py) |
| [ABC185 F](ABC185/F.md) | Range Xor Query | BITはXORでも使える | [F.py](ABC185/F.py) |
| [ABC186 A](ABC186/A.md) | Brick | 割り算の切り捨て | [A.py](ABC186/A.py) |
| [ABC186 B](ABC186/B.md) | Blocks on Grid | 最小にそろえる | [B.py](ABC186/B.py) |
| [ABC186 C](ABC186/C.md) | Unlucky 7 | 文字列にして調べる | [C.py](ABC186/C.py) |
| [ABC186 D](ABC186/D.md) | Sum of difference | 並べ替えると絶対値が外れる | [D.py](ABC186/D.py) |
| [ABC186 E](ABC186/E.md) | Throne | 1次の合同式 | [E.py](ABC186/E.py) |
| [ABC186 F](ABC186/F.md) | Rook on Grid | 1行ずつ見ながら数える | [F.py](ABC186/F.py) |
| [ABC187 A](ABC187/A.md) | Large Digits | 桁の和の大きい方 | [A.py](ABC187/A.py) |
| [ABC187 B](ABC187/B.md) | Gentle Pairs | 傾きを掛け算で調べる | [B.py](ABC187/B.py) |
| [ABC187 C](ABC187/C.md) | 1-SAT | 集合で探す | [C.py](ABC187/C.py) |
| [ABC187 D](ABC187/D.md) | Choose Me | 差がどれだけ縮むか | [D.py](ABC187/D.py) |
| [ABC187 E](ABC187/E.md) | Through Path | 根から配る | [E.py](ABC187/E.py) |
| [ABC187 F](ABC187/F.md) | Close Group | 部分集合に分けるDP | [F.py](ABC187/F.py) |
| [ABC188 A](ABC188/A.md) | Three-Point Shot | 差が 3 より小さいか | [A.py](ABC188/A.py) |
| [ABC188 B](ABC188/B.md) | Orthogonality | 掛けて足す | [B.py](ABC188/B.py) |
| [ABC188 C](ABC188/C.md) | ABC Tournament | 決勝の相手を考える | [C.py](ABC188/C.py) |
| [ABC188 D](ABC188/D.md) | Snuke Prime | イベントを日付順に | [D.py](ABC188/D.py) |
| [ABC188 E](ABC188/E.md) | Peddler | 番号順のDP | [E.py](ABC188/E.py) |
| [ABC188 F](ABC188/F.md) | +1-1x2 | ゴールから逆に半分にする | [F.py](ABC188/F.py) |
| [ABC189 A](ABC189/A.md) | Slot | 全部同じか | [A.py](ABC189/A.py) |
| [ABC189 B](ABC189/B.md) | Alcoholic | 100 倍して整数でくらべる | [B.py](ABC189/B.py) |
| [ABC189 C](ABC189/C.md) | Mandarin Orange | 一番低い皿を決める | [C.py](ABC189/C.py) |
| [ABC189 D](ABC189/D.md) | Logical Expression | TrueとFalseの個数 | [D.py](ABC189/D.py) |
| [ABC189 E](ABC189/E.md) | Rotate and Flip | 変換を先にまとめる | [E.py](ABC189/E.py) |
| [ABC189 F](ABC189/F.md) | Sugoroku2 | 答えを文字で置く | [F.py](ABC189/F.py) |
| [ABC190 A](ABC190/A.md) | Very Very Primitive Game | 先になくなる方を考える | [A.py](ABC190/A.py) |
| [ABC190 B](ABC190/B.md) | Magic 3 | 1つでも合えばよい | [B.py](ABC190/B.py) |
| [ABC190 C](ABC190/C.md) | Bowls and Dishes | 選び方を全部試す | [C.py](ABC190/C.py) |
| [ABC190 D](ABC190/D.md) | Staircase Sequences | 奇数の約数 | [D.py](ABC190/D.py) |
| [ABC190 E](ABC190/E.md) | Magical Ornament | BFS + 順番のDP | [E.py](ABC190/E.py) |
| [ABC190 F](ABC190/F.md) | Shift and Inversions | 1つ動かしたときの変化 | [F.py](ABC190/F.py) |

## ABC191～200

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC191 A](ABC191/A.md) | Vanishing Pitch | 消えている範囲を距離で考える | [A.py](ABC191/A.py) |
| [ABC191 B](ABC191/B.md) | Remove It | 条件に合うものだけ残す | [B.py](ABC191/B.py) |
| [ABC191 C](ABC191/C.md) | Digital Graffiti | 角の数を数える | [C.py](ABC191/C.py) |
| [ABC191 D](ABC191/D.md) | Circle Lattice Points | 整数に直して数える | [D.py](ABC191/D.py) |
| [ABC191 E](ABC191/E.md) | Come Back Quickly | 最初の1歩を特別に | [E.py](ABC191/E.py) |
| [ABC191 F](ABC191/F.md) | GCD or MIN | 約数ごとに最大公約数を計算 | [F.py](ABC191/F.py) |
| [ABC192 A](ABC192/A.md) | Star | 次の倍数まで | [A.py](ABC192/A.py) |
| [ABC192 B](ABC192/B.md) | uNrEaDaBlE sTrInG | 1つおきに調べる | [B.py](ABC192/B.py) |
| [ABC192 C](ABC192/C.md) | Kaprekar Number | そのまま計算する | [C.py](ABC192/C.py) |
| [ABC192 D](ABC192/D.md) | Base n | 1桁だけ特別 | [D.py](ABC192/D.py) |
| [ABC192 E](ABC192/E.md) | Train | 待ち時間のあるダイクストラ | [E.py](ABC192/E.py) |
| [ABC192 F](ABC192/F.md) | Potion | 個数を決めて、余りごとの最大 | [F.py](ABC192/F.py) |
| [ABC193 A](ABC193/A.md) | Discount | 割引の割合 | [A.py](ABC193/A.py) |
| [ABC193 B](ABC193/B.md) | Play Snuke | 着いたときに残っている店の最安 | [B.py](ABC193/B.py) |
| [ABC193 C](ABC193/C.md) | Unexpressed | 表せるものを数えて引く | [C.py](ABC193/C.py) |
| [ABC193 D](ABC193/D.md) | Poker | 裏のカードを全部試す | [D.py](ABC193/D.py) |
| [ABC193 E](ABC193/E.md) | Oversleeping | 中国剰余定理 | [E.py](ABC193/E.py) |
| [ABC193 F](ABC193/F.md) | Zebraness | 市松模様に反転して最小カット | [F.py](ABC193/F.py) |
| [ABC194 A](ABC194/A.md) | I Scream | 上から順に調べる | [A.py](ABC194/A.py) |
| [ABC194 B](ABC194/B.md) | Job Assignment | 2人の組を全部試す | [B.py](ABC194/B.py) |
| [ABC194 C](ABC194/C.md) | Squared Error | 式を展開する | [C.py](ABC194/C.py) |
| [ABC194 D](ABC194/D.md) | Journey | 新しい頂点が出るまでの回数 | [D.py](ABC194/D.py) |
| [ABC194 E](ABC194/E.md) | Mex Min | 出てこない区間があるか | [E.py](ABC194/E.py) |
| [ABC194 F](ABC194/F.md) | Digits Paradise in Hexadecimal | 上限と同じか、小さいか | [F.py](ABC194/F.py) |
| [ABC195 A](ABC195/A.md) | Health M Death | 倍数か | [A.py](ABC195/A.py) |
| [ABC195 B](ABC195/B.md) | Many Oranges | 個数の範囲を求める | [B.py](ABC195/B.py) |
| [ABC195 C](ABC195/C.md) | Comma | コンマの位置ごとに数える | [C.py](ABC195/C.py) |
| [ABC195 D](ABC195/D.md) | Shipping Center | 小さい箱から、一番価値の高い荷物 | [D.py](ABC195/D.py) |
| [ABC195 E](ABC195/E.md) | Lucky 7 Battle | 勝てる余りの集合を後ろから | [E.py](ABC195/E.py) |
| [ABC195 F](ABC195/F.md) | Coprime Present | 使った素数の集合 | [F.py](ABC195/F.py) |
| [ABC196 A](ABC196/A.md) | Difference Max | 大きい方から小さい方を引く | [A.py](ABC196/A.py) |
| [ABC196 B](ABC196/B.md) | Round Down | 文字列のまま切る | [B.py](ABC196/B.py) |
| [ABC196 C](ABC196/C.md) | Doubled | 前半だけを数える | [C.py](ABC196/C.py) |
| [ABC196 D](ABC196/D.md) | Hanjo | 左上から順に置く | [D.py](ABC196/D.py) |
| [ABC196 E](ABC196/E.md) | Filters | 関数をまとめる | [E.py](ABC196/E.py) |
| [ABC196 F](ABC196/F.md) | Substring 2 | 違う文字の数をFFTで | [F.py](ABC196/F.py) |
| [ABC197 A](ABC197/A.md) | Rotate | 先頭を後ろへ | [A.py](ABC197/A.py) |
| [ABC197 B](ABC197/B.md) | Visibility | 4方向に進んで数える | [B.py](ABC197/B.py) |
| [ABC197 C](ABC197/C.md) | ORXOR | 1つずつ「切る・切らない」 | [C.py](ABC197/C.py) |
| [ABC197 D](ABC197/D.md) | Opposite | 中心のまわりに回転 | [D.py](ABC197/D.py) |
| [ABC197 E](ABC197/E.md) | Traveler | 左端か右端で終わる | [E.py](ABC197/E.py) |
| [ABC197 F](ABC197/F.md) | Construct a Palindrome | 両端から同時に歩く | [F.py](ABC197/F.py) |
| [ABC198 A](ABC198/A.md) | Div | 片方を決めれば決まる | [A.py](ABC198/A.py) |
| [ABC198 B](ABC198/B.md) | Palindrome with leading zeros | 後ろの 0 を取り除く | [B.py](ABC198/B.py) |
| [ABC198 C](ABC198/C.md) | Compass Walking | 近すぎるときは2歩 | [C.py](ABC198/C.py) |
| [ABC198 D](ABC198/D.md) | Send More Money | 筆算のように下の桁から | [D.py](ABC198/D.py) |
| [ABC198 E](ABC198/E.md) | Unique Color | 道の途中の色の数 | [E.py](ABC198/E.py) |
| [ABC198 F](ABC198/F.md) | Cube | バーンサイドの補題 | [F.py](ABC198/F.py) |
| [ABC199 A](ABC199/A.md) | Square Inequality | 式をそのまま調べる | [A.py](ABC199/A.py) |
| [ABC199 B](ABC199/B.md) | Intersection | 全部の範囲の重なり | [B.py](ABC199/B.py) |
| [ABC199 C](ABC199/C.md) | IPFL | 入れ替えたかどうかを覚える | [C.py](ABC199/C.py) |
| [ABC199 D](ABC199/D.md) | RGB Coloring 2 | つながっている順に塗る | [D.py](ABC199/D.py) |
| [ABC199 E](ABC199/E.md) | Permutation | 前から使った数の集合 | [E.py](ABC199/E.py) |
| [ABC199 F](ABC199/F.md) | Graph Smoothing | 期待値の変化は行列 | [F.py](ABC199/F.py) |
| [ABC200 A](ABC200/A.md) | Century | 100 年ごとの切り上げ | [A.py](ABC200/A.py) |
| [ABC200 B](ABC200/B.md) | 200th ABC-200 | そのまま K 回行う | [B.py](ABC200/B.py) |
| [ABC200 C](ABC200/C.md) | Ringo's Favorite Numbers 2 | 余りが同じペア | [C.py](ABC200/C.py) |
| [ABC200 D](ABC200/D.md) | Happy Birthday! 2 | 8個あれば必ず見つかる | [D.py](ABC200/D.py) |
| [ABC200 E](ABC200/E.md) | Patisserie ABC 2 | 順に絞り込む | [E.py](ABC200/E.py) |
| [ABC200 F](ABC200/F.md) | Minflip Summation | 円にして数える | [F.py](ABC200/F.py) |

## ABC201～210

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC201 A](ABC201/A.md) | Tiny Arithmetic Sequence | 並べ替えて真ん中を見る | [A.py](ABC201/A.py) |
| [ABC201 B](ABC201/B.md) | Do you know the second highest mountain? | 高さで並べて2番目 | [B.py](ABC201/B.py) |
| [ABC201 C](ABC201/C.md) | Secret Number | 10000通りを全部調べる | [C.py](ABC201/C.py) |
| [ABC201 D](ABC201/D.md) | Game in Momotetsu World | 自分の得点 − 相手の得点 | [D.py](ABC201/D.py) |
| [ABC201 E](ABC201/E.md) | Xor Distances | 根からのXORとビットごと | [E.py](ABC201/E.py) |
| [ABC201 F](ABC201/F.md) | Insertion Sort | 動かさない人を選ぶ | [F.py](ABC201/F.py) |
| [ABC202 A](ABC202/A.md) | Three Dice | 反対の面は 7 から引く | [A.py](ABC202/A.py) |
| [ABC202 B](ABC202/B.md) | 180° | 逆にして文字を変える | [B.py](ABC202/B.py) |
| [ABC202 C](ABC202/C.md) | Made Up | 数えて掛ける | [C.py](ABC202/C.py) |
| [ABC202 D](ABC202/D.md) | aab aba baa | 先頭の文字から決める | [D.py](ABC202/D.py) |
| [ABC202 E](ABC202/E.md) | Count Descendants | 行きと帰りの時刻 | [E.py](ABC202/E.py) |
| [ABC202 F](ABC202/F.md) | Integer Convex Hull | 凸多角形を角度順に作る | [F.py](ABC202/F.py) |
| [ABC203 A](ABC203/A.md) | Chinchirorin | 同じ2つを探す | [A.py](ABC203/A.py) |
| [ABC203 B](ABC203/B.md) | AtCoder Condominium | 部屋番号を全部足す | [B.py](ABC203/B.py) |
| [ABC203 C](ABC203/C.md) | Friends and Travel costs | 会う順に進む | [C.py](ABC203/C.py) |
| [ABC203 D](ABC203/D.md) | Pond | 中央値は二分探索で「より大きい数」を数える | [D.py](ABC203/D.py) |
| [ABC203 E](ABC203/E.md) | White Pawn | 変わる列だけ更新する | [E.py](ABC203/E.py) |
| [ABC203 F](ABC203/F.md) | Weed | 操作回数は少ない | [F.py](ABC203/F.py) |
| [ABC204 A](ABC204/A.md) | Rock-paper-scissors | あいこの条件 | [A.py](ABC204/A.py) |
| [ABC204 B](ABC204/B.md) | Nuts | 10 をこえた分だけ足す | [B.py](ABC204/B.py) |
| [ABC204 C](ABC204/C.md) | Tour | 全部の町から探索 | [C.py](ABC204/C.py) |
| [ABC204 D](ABC204/D.md) | Cooking | 半分に近い合計を作る | [D.py](ABC204/D.py) |
| [ABC204 E](ABC204/E.md) | Rush Hour 2 | 待つなら√Dあたりまで | [E.py](ABC204/E.py) |
| [ABC204 F](ABC204/F.md) | Hanjo 2 | 列の状態を行列の累乗で | [F.py](ABC204/F.py) |
| [ABC205 A](ABC205/A.md) | kcal | 割合の計算 | [A.py](ABC205/A.py) |
| [ABC205 B](ABC205/B.md) | Permutation Check | 並べ替えてくらべる | [B.py](ABC205/B.py) |
| [ABC205 C](ABC205/C.md) | POW | 符号に注意してくらべる | [C.py](ABC205/C.py) |
| [ABC205 D](ABC205/D.md) | Kth Excluded | 除いた後の番号で二分探索 | [D.py](ABC205/D.py) |
| [ABC205 E](ABC205/E.md) | White and Black Balls | 道を折り返す | [E.py](ABC205/E.py) |
| [ABC205 F](ABC205/F.md) | Grid and Tokens | 行→駒→列に流す | [F.py](ABC205/F.py) |
| [ABC206 A](ABC206/A.md) | Maxi-Buying | 切り捨てを整数で | [A.py](ABC206/A.py) |
| [ABC206 B](ABC206/B.md) | Savings | 1日ずつ足す | [B.py](ABC206/B.py) |
| [ABC206 C](ABC206/C.md) | Swappable | 全体から同じものを引く | [C.py](ABC206/C.py) |
| [ABC206 D](ABC206/D.md) | KAIBUNsyo | 同じにする数をつなぐ | [D.py](ABC206/D.py) |
| [ABC206 E](ABC206/E.md) | Divide Both | 最大公約数ごとに数える | [E.py](ABC206/E.py) |
| [ABC206 F](ABC206/F.md) | Interval Game 2 | 区間を選ぶと左右に分かれる | [F.py](ABC206/F.py) |
| [ABC207 A](ABC207/A.md) | Repression | 一番小さいものを除く | [A.py](ABC207/A.py) |
| [ABC207 B](ABC207/B.md) | Hydrate | 1回で差がどれだけ縮まるか | [B.py](ABC207/B.py) |
| [ABC207 C](ABC207/C.md) | Many Segments | 端を0.5ずらす | [C.py](ABC207/C.py) |
| [ABC207 D](ABC207/D.md) | Congruence Points | 重心を合わせて回転 | [D.py](ABC207/D.py) |
| [ABC207 E](ABC207/E.md) | Mod i | 余りごとの合計を持つ | [E.py](ABC207/E.py) |
| [ABC207 F](ABC207/F.md) | Tree Patrolling | 警備の状態を3つに分ける | [F.py](ABC207/F.py) |
| [ABC208 A](ABC208/A.md) | Rolling Dice | 最小と最大の間か | [A.py](ABC208/A.py) |
| [ABC208 B](ABC208/B.md) | Factorial Yen Coin | 大きい硬貨から使う | [B.py](ABC208/B.py) |
| [ABC208 C](ABC208/C.md) | Fair Candy Distribution | 商と余り | [C.py](ABC208/C.py) |
| [ABC208 D](ABC208/D.md) | Shortest Path Queries 2 | ワーシャルフロイドの途中経過 | [D.py](ABC208/D.py) |
| [ABC208 E](ABC208/E.md) | Digit Products | 積の種類は少ない | [E.py](ABC208/E.py) |
| [ABC208 F](ABC208/F.md) | Cumulative Sum | 多項式なら少しの値で決まる | [F.py](ABC208/F.py) |
| [ABC209 A](ABC209/A.md) | Counting | 個数が 0 になる場合 | [A.py](ABC209/A.py) |
| [ABC209 B](ABC209/B.md) | Can you buy them all? | 偶数番目の個数だけ引く | [B.py](ABC209/B.py) |
| [ABC209 C](ABC209/C.md) | Not Equal | 小さい順に決める | [C.py](ABC209/C.py) |
| [ABC209 D](ABC209/D.md) | Collision | 距離の偶奇だけ | [D.py](ABC209/D.py) |
| [ABC209 E](ABC209/E.md) | Shiritori | 負けから逆にたどる | [E.py](ABC209/E.py) |
| [ABC209 F](ABC209/F.md) | Deforestation | 大小の条件を満たす並べ方 | [F.py](ABC209/F.py) |
| [ABC210 A](ABC210/A.md) | Cabbages | 途中から値段が変わる | [A.py](ABC210/A.py) |
| [ABC210 B](ABC210/B.md) | Bouzu Mekuri | 最初の 1 の場所 | [B.py](ABC210/B.py) |
| [ABC210 C](ABC210/C.md) | Colorful Candies | 窓をずらす | [C.py](ABC210/C.py) |
| [ABC210 D](ABC210/D.md) | National Railway | 片方の駅を先に選ぶ | [D.py](ABC210/D.py) |
| [ABC210 E](ABC210/E.md) | Ring MST | 最大公約数とクラスカル法 | [E.py](ABC210/E.py) |
| [ABC210 F](ABC210/F.md) | Coprime Solitaire | 2-SAT と「多くても1つ」 | [F.py](ABC210/F.py) |

## ABC211～220

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC211 A](ABC211/A.md) | Blood Pressure | 式の通りに計算する | [A.py](ABC211/A.py) |
| [ABC211 B](ABC211/B.md) | Cycle Hit | 全部違うか | [B.py](ABC211/B.py) |
| [ABC211 C](ABC211/C.md) | chokudai | 何文字目まで選んだか | [C.py](ABC211/C.py) |
| [ABC211 D](ABC211/D.md) | Number of Shortest paths | BFSで道の数も数える | [D.py](ABC211/D.py) |
| [ABC211 E](ABC211/E.md) | Red Polyomino | 1マスずつ大きくする | [E.py](ABC211/E.py) |
| [ABC211 F](ABC211/F.md) | Rectilinear Polygons | 縦の辺で足し引きする | [F.py](ABC211/F.py) |
| [ABC212 A](ABC212/A.md) | Alloy | 0 かどうかで分ける | [A.py](ABC212/A.py) |
| [ABC212 B](ABC212/B.md) | Weak Password | となりとの差をまとめて見る | [B.py](ABC212/B.py) |
| [ABC212 C](ABC212/C.md) | Min Difference | 並べ替えて近い相手を探す | [C.py](ABC212/C.py) |
| [ABC212 D](ABC212/D.md) | Querying Multiset | 足した合計だけを覚える | [D.py](ABC212/D.py) |
| [ABC212 E](ABC212/E.md) | Safety Journey | 通れない道だけを引く | [E.py](ABC212/E.py) |
| [ABC212 F](ABC212/F.md) | Greedy Takahashi | バスの乗り継ぎをダブリング | [F.py](ABC212/F.py) |
| [ABC212 G](ABC212/G.md) | Power Pair | 位数ごとに数える | [G.py](ABC212/G.py) |
| [ABC212 H](ABC212/H.md) | Nim Counting | XORの畳み込み | [H.py](ABC212/H.py) |
| [ABC213 A](ABC213/A.md) | Bitwise Exclusive Or | もう一度 xor する | [A.py](ABC213/A.py) |
| [ABC213 B](ABC213/B.md) | Booby Prize | 点と番号の組を並べる | [B.py](ABC213/B.py) |
| [ABC213 C](ABC213/C.md) | Reorder Cards | 座標圧縮 | [C.py](ABC213/C.py) |
| [ABC213 D](ABC213/D.md) | Takahashi Tour | 番号の小さい順のDFS | [D.py](ABC213/D.py) |
| [ABC213 E](ABC213/E.md) | Stronger Takahashi | 0-1 BFS | [E.py](ABC213/E.py) |
| [ABC213 F](ABC213/F.md) | Common Prefixes | 接尾辞オートマトン | [F.py](ABC213/F.py) |
| [ABC213 G](ABC213/G.md) | Connectivity 2 | つながっている集合を数える | [G.py](ABC213/G.py) |
| [ABC213 H](ABC213/H.md) | Stroll | 分割統治で畳み込む | [H.py](ABC213/H.py) |
| [ABC214 A](ABC214/A.md) | New Generation ABC | 境目で分ける | [A.py](ABC214/A.py) |
| [ABC214 B](ABC214/B.md) | How many? | 3つの数を全部試す | [B.py](ABC214/B.py) |
| [ABC214 C](ABC214/C.md) | Distribution | 円を2周する | [C.py](ABC214/C.py) |
| [ABC214 D](ABC214/D.md) | Sum of Maximum Weights | 軽い辺から順につなぐ | [D.py](ABC214/D.py) |
| [ABC214 E](ABC214/E.md) | Packing Under Range Regulations | 期限の早いものから入れる | [E.py](ABC214/E.py) |
| [ABC214 F](ABC214/F.md) | Substrings | 一番左の選び方だけを数える | [F.py](ABC214/F.py) |
| [ABC214 G](ABC214/G.md) | Three Permutations | だめな場所を選ぶ包除原理 | [G.py](ABC214/G.py) |
| [ABC214 H](ABC214/H.md) | Collecting | まとめてから費用を流す | [H.py](ABC214/H.py) |
| [ABC215 A](ABC215/A.md) | Your First Judge | 文字列が同じか | [A.py](ABC215/A.py) |
| [ABC215 B](ABC215/B.md) | log2(N) | 2倍しながら数える | [B.py](ABC215/B.py) |
| [ABC215 C](ABC215/C.md) | One More aab aba baa | 並べ替えを全部作る | [C.py](ABC215/C.py) |
| [ABC215 D](ABC215/D.md) | Coprime 2 | 倍数に印を付ける | [D.py](ABC215/D.py) |
| [ABC215 E](ABC215/E.md) | Chain Contestant | 出たコンテストの集合 | [E.py](ABC215/E.py) |
| [ABC215 F](ABC215/F.md) | Dist Max 2 | 二分探索と、前にある点の最大・最小 | [F.py](ABC215/F.py) |
| [ABC215 G](ABC215/G.md) | Colorful Candies 2 | 個数が同じ色をまとめる | [G.py](ABC215/G.py) |
| [ABC215 H](ABC215/H.md) | Cabbage Master | ホールの定理 | [H.py](ABC215/H.py) |
| [ABC216 A](ABC216/A.md) | Signed Difficulty | 小数点で分ける | [A.py](ABC216/A.py) |
| [ABC216 B](ABC216/B.md) | Same Name | 行ごと集合に入れる | [B.py](ABC216/B.py) |
| [ABC216 C](ABC216/C.md) | Many Balls | 逆向きに考える | [C.py](ABC216/C.py) |
| [ABC216 D](ABC216/D.md) | Pair of Balls | 一番上にそろった色を取る | [D.py](ABC216/D.py) |
| [ABC216 E](ABC216/E.md) | Amusement Park | 何点以上に全部乗るか | [E.py](ABC216/E.py) |
| [ABC216 F](ABC216/F.md) | Max Sum Counting | Aの順に並べて部分和 | [F.py](ABC216/F.py) |
| [ABC216 G](ABC216/G.md) | 01Sequence | 右端の順に、できるだけ右へ置く | [G.py](ABC216/G.py) |
| [ABC216 H](ABC216/H.md) | Random Robots | 交わらない道と行列式 | [H.py](ABC216/H.py) |
| [ABC217 A](ABC217/A.md) | Lexicographic Order | 辞書順の比較 | [A.py](ABC217/A.py) |
| [ABC217 B](ABC217/B.md) | AtCoder Quiz | 残りの1つを探す | [B.py](ABC217/B.py) |
| [ABC217 C](ABC217/C.md) | Inverse of Permutation | 場所と値を入れ替える | [C.py](ABC217/C.py) |
| [ABC217 D](ABC217/D.md) | Cutting Woods | 切った場所を並べておく | [D.py](ABC217/D.py) |
| [ABC217 E](ABC217/E.md) | Sorting Queries | 並べ替えた部分とまだの部分 | [E.py](ABC217/E.py) |
| [ABC217 F](ABC217/F.md) | Make Pair | 左端の相手を決める区間DP | [F.py](ABC217/F.py) |
| [ABC217 G](ABC217/G.md) | Groups | 1人ずつグループに入れる | [G.py](ABC217/G.py) |
| [ABC217 H](ABC217/H.md) | Snuketoon | Slope trick | [H.py](ABC217/H.py) |
| [ABC218 A](ABC218/A.md) | Weather Forecast | N 文字目を見る | [A.py](ABC218/A.py) |
| [ABC218 B](ABC218/B.md) | qwerty | 番号を文字に直す | [B.py](ABC218/B.py) |
| [ABC218 C](ABC218/C.md) | Shapes | 左上にそろえてくらべる | [C.py](ABC218/C.py) |
| [ABC218 D](ABC218/D.md) | Rectangles | 対角線の2点を決める | [D.py](ABC218/D.py) |
| [ABC218 E](ABC218/E.md) | Destruction | 残す辺を選ぶ | [E.py](ABC218/E.py) |
| [ABC218 F](ABC218/F.md) | Blocked Roads | 最短経路の辺だけ調べ直す | [F.py](ABC218/F.py) |
| [ABC218 G](ABC218/G.md) | Game on Tree 2 | 木の上のゲームと中央値 | [G.py](ABC218/G.py) |
| [ABC218 H](ABC218/H.md) | Red and Blue Lamps | 選んだものを取り消せる貪欲法 | [H.py](ABC218/H.py) |
| [ABC219 A](ABC219/A.md) | AtCoder Quiz 2 | 次の境目までの差 | [A.py](ABC219/A.py) |
| [ABC219 B](ABC219/B.md) | Maritozzo | 番号の文字列をつなげる | [B.py](ABC219/B.py) |
| [ABC219 C](ABC219/C.md) | Neo-lexicographic Ordering | 文字を置き換えて並べ替える | [C.py](ABC219/C.py) |
| [ABC219 D](ABC219/D.md) | Strange Lunchbox | 必要な分より多くてもよいDP | [D.py](ABC219/D.py) |
| [ABC219 E](ABC219/E.md) | Moat | 囲む形を全部試す | [E.py](ABC219/E.py) |
| [ABC219 F](ABC219/F.md) | Cleaning Robot | ずれが同じものをまとめる | [F.py](ABC219/F.py) |
| [ABC219 G](ABC219/G.md) | Propagation | つながりの多い頂点は後回し | [G.py](ABC219/G.py) |
| [ABC219 H](ABC219/H.md) | Candles | これから消す本数を先に決める | [H.py](ABC219/H.py) |
| [ABC220 A](ABC220/A.md) | Find Multiple | B 以下で最大の倍数 | [A.py](ABC220/A.py) |
| [ABC220 B](ABC220/B.md) | Base K | K 進数を読む | [B.py](ABC220/B.py) |
| [ABC220 C](ABC220/C.md) | Long Sequence | 何周するかを割り算で | [C.py](ABC220/C.py) |
| [ABC220 D](ABC220/D.md) | FG operation | 今の値だけを状態にする | [D.py](ABC220/D.py) |
| [ABC220 E](ABC220/E.md) | Distance on Large Perfect Binary Tree | 一番上の頂点を決める | [E.py](ABC220/E.py) |
| [ABC220 F](ABC220/F.md) | Distance Sums 2 | 隣に移ると変わる分だけ | [F.py](ABC220/F.py) |
| [ABC220 G](ABC220/G.md) | Isosceles Trapezium | 垂直二等分線でまとめる | [G.py](ABC220/G.py) |
| [ABC220 H](ABC220/H.md) | Security Camera | 半分全列挙とアダマール変換 | [H.py](ABC220/H.py) |

## ABC221～230

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC221 A](ABC221/A.md) | Seismic magnitude scales | 差の回数だけ掛ける | [A.py](ABC221/A.py) |
| [ABC221 B](ABC221/B.md) | typo | 入れかえを全部試す | [B.py](ABC221/B.py) |
| [ABC221 C](ABC221/C.md) | Select Mul | 数字の分け方を全部試す | [C.py](ABC221/C.py) |
| [ABC221 D](ABC221/D.md) | Online games | 変化のある日だけ見る | [D.py](ABC221/D.py) |
| [ABC221 E](ABC221/E.md) | LEQ | 両端を決めて、間は自由 | [E.py](ABC221/E.py) |
| [ABC221 F](ABC221/F.md) | Diameter set | 直径の真ん中から数える | [F.py](ABC221/F.py) |
| [ABC221 G](ABC221/G.md) | Jumping sequence | 45度回して2つの問題に分ける | [G.py](ABC221/G.py) |
| [ABC221 H](ABC221/H.md) | Count Multiset | 全部から1を引く | [H.py](ABC221/H.py) |
| [ABC222 A](ABC222/A.md) | Four Digits | 0 をつけて4桁にする | [A.py](ABC222/A.py) |
| [ABC222 B](ABC222/B.md) | Failing Grade | P より小さい人数 | [B.py](ABC222/B.py) |
| [ABC222 C](ABC222/C.md) | Swiss-System Tournament | 書いてある通りに進める | [C.py](ABC222/C.py) |
| [ABC222 D](ABC222/D.md) | Between Two Arrays | 累積和を使うDP | [D.py](ABC222/D.py) |
| [ABC222 E](ABC222/E.md) | Red and Blue Tree | 通る回数を数えて部分和 | [E.py](ABC222/E.py) |
| [ABC222 F](ABC222/F.md) | Expensive Expense | 重み付きの直径 | [F.py](ABC222/F.py) |
| [ABC222 G](ABC222/G.md) | 222 | 位数を求める | [G.py](ABC222/G.py) |
| [ABC222 H](ABC222/H.md) | Beautiful Binary Tree | 木の数え上げとラグランジュの反転公式 | [H.py](ABC222/H.py) |
| [ABC223 A](ABC223/A.md) | Exact Price | 0 円に注意 | [A.py](ABC223/A.py) |
| [ABC223 B](ABC223/B.md) | String Shifting | 回した文字列を全部作る | [B.py](ABC223/B.py) |
| [ABC223 C](ABC223/C.md) | Doukasen | 半分の時間まで進める | [C.py](ABC223/C.py) |
| [ABC223 D](ABC223/D.md) | Restricted Permutation | 小さい番号から選ぶトポロジカルソート | [D.py](ABC223/D.py) |
| [ABC223 E](ABC223/E.md) | Placing Rectangles | 1つずつ端から切り取る | [E.py](ABC223/E.py) |
| [ABC223 F](ABC223/F.md) | Parenthesis Checking | 合計と最小値を持つセグメント木 | [F.py](ABC223/F.py) |
| [ABC223 G](ABC223/G.md) | Vertex Deletion | 全部の頂点を根にしたマッチング | [G.py](ABC223/G.py) |
| [ABC223 H](ABC223/H.md) | Xor Query | 新しい数を優先する基底 | [H.py](ABC223/H.py) |
| [ABC224 A](ABC224/A.md) | Tires | 最後の文字で分ける | [A.py](ABC224/A.py) |
| [ABC224 B](ABC224/B.md) | Mongeness | 4つの場所の組を全部試す | [B.py](ABC224/B.py) |
| [ABC224 C](ABC224/C.md) | Triangle? | 一直線かどうか | [C.py](ABC224/C.py) |
| [ABC224 D](ABC224/D.md) | 8 Puzzle on Graph | 状態を全部まわるBFS | [D.py](ABC224/D.py) |
| [ABC224 E](ABC224/E.md) | Integers on Grid | 大きい数から決める | [E.py](ABC224/E.py) |
| [ABC224 F](ABC224/F.md) | Problem where +s Separate Digits | 最後の項の合計も持つ | [F.py](ABC224/F.py) |
| [ABC224 G](ABC224/G.md) | Roll or Increment | 振り直しをやめる範囲を決める | [G.py](ABC224/G.py) |
| [ABC224 H](ABC224/H.md) | Security Camera 2 | 反対側の問題（双対）を費用流で解く | [H.py](ABC224/H.py) |
| [ABC225 A](ABC225/A.md) | Distinct Strings | 種類の数で決まる | [A.py](ABC225/A.py) |
| [ABC225 B](ABC225/B.md) | Star or Not | つながりの数を調べる | [B.py](ABC225/B.py) |
| [ABC225 C](ABC225/C.md) | Calendar Validator | 左上から全部確かめる | [C.py](ABC225/C.py) |
| [ABC225 D](ABC225/D.md) | Play Train | 前と後ろを覚える | [D.py](ABC225/D.py) |
| [ABC225 E](ABC225/E.md) | フ | 角度の区間スケジューリング | [E.py](ABC225/E.py) |
| [ABC225 F](ABC225/F.md) | String Cards | 並べる順番を決めてから後ろからDP | [F.py](ABC225/F.py) |
| [ABC225 G](ABC225/G.md) | X | 燃やす埋める問題 | [G.py](ABC225/G.py) |
| [ABC225 H](ABC225/H.md) | Social Distance 2 | 間隔の積を母関数で | [H.py](ABC225/H.py) |
| [ABC226 A](ABC226/A.md) | Round decimals | 小数点の次の1桁を見る | [A.py](ABC226/A.py) |
| [ABC226 B](ABC226/B.md) | Counting Arrays | 1行をそのまま1つとして覚える | [B.py](ABC226/B.py) |
| [ABC226 C](ABC226/C.md) | Martial artist | 必要なものを後ろからたどる | [C.py](ABC226/C.py) |
| [ABC226 D](ABC226/D.md) | Teleportation | 向きをそろえて数える | [D.py](ABC226/D.py) |
| [ABC226 E](ABC226/E.md) | Just one | 頂点の数と辺の数 | [E.py](ABC226/E.py) |
| [ABC226 F](ABC226/F.md) | Score of Permutations | 輪の長さの最小公倍数 | [F.py](ABC226/F.py) |
| [ABC226 G](ABC226/G.md) | The baggage | 重い荷物から、ぴったりの人へ | [G.py](ABC226/G.py) |
| [ABC226 H](ABC226/H.md) | Random Kth Max | 長さ1の区間に分ける | [H.py](ABC226/H.py) |
| [ABC227 A](ABC227/A.md) | Last Card | 0 から数えて余りを取る | [A.py](ABC227/A.py) |
| [ABC227 B](ABC227/B.md) | KEYENCE building | あり得る値を全部作る | [B.py](ABC227/B.py) |
| [ABC227 C](ABC227/C.md) | ABC conjecture | 小さい2つを決める | [C.py](ABC227/C.py) |
| [ABC227 D](ABC227/D.md) | Project Planning | プロジェクトの数を決め打つ | [D.py](ABC227/D.py) |
| [ABC227 E](ABC227/E.md) | Swap | 前から何文字目を使うか | [E.py](ABC227/E.py) |
| [ABC227 F](ABC227/F.md) | Treasure Hunting | 大きいK個の和を式にする | [F.py](ABC227/F.py) |
| [ABC227 G](ABC227/G.md) | Divisors of Binomial Coefficient | 素因数の指数を引き算で | [G.py](ABC227/G.py) |
| [ABC227 H](ABC227/H.md) | Eat Them All | 一筆書きを作る | [H.py](ABC227/H.py) |
| [ABC228 A](ABC228/A.md) | On and Off | 日付をまたぐ場合を分ける | [A.py](ABC228/A.py) |
| [ABC228 B](ABC228/B.md) | Takahashi's Secret | 知っている人に着くまで進む | [B.py](ABC228/B.py) |
| [ABC228 C](ABC228/C.md) | Final Day | 満点を取ってもらう | [C.py](ABC228/C.py) |
| [ABC228 D](ABC228/D.md) | Linear Probing | 次の空きをUnion-Findで | [D.py](ABC228/D.py) |
| [ABC228 E](ABC228/E.md) | Integer Sequence Fair | 指数の余りは P−1 で | [E.py](ABC228/E.py) |
| [ABC228 F](ABC228/F.md) | Stamp Game | 2次元の累積和と窓の最大値 | [F.py](ABC228/F.py) |
| [ABC228 G](ABC228/G.md) | Digits on Grid | 今いるかもしれない場所の集合 | [G.py](ABC228/G.py) |
| [ABC228 H](ABC228/H.md) | Histogram | 直線の最小値で速くするDP | [H.py](ABC228/H.py) |
| [ABC229 A](ABC229/A.md) | First Grid | だめな形は2つだけ | [A.py](ABC229/A.py) |
| [ABC229 B](ABC229/B.md) | Hard Calculation | 各桁の和が10以上か | [B.py](ABC229/B.py) |
| [ABC229 C](ABC229/C.md) | Cheese | おいしい順に使う | [C.py](ABC229/C.py) |
| [ABC229 D](ABC229/D.md) | Longest X | 「.」の場所だけを見る | [D.py](ABC229/D.py) |
| [ABC229 E](ABC229/E.md) | Graph Destruction | 消すのを逆から見る | [E.py](ABC229/E.py) |
| [ABC229 F](ABC229/F.md) | Make Bipartite | 色を塗る輪のDP | [F.py](ABC229/F.py) |
| [ABC229 G](ABC229/G.md) | Longest Y | 番号を引いて、真ん中に集める | [G.py](ABC229/G.py) |
| [ABC229 H](ABC229/H.md) | Advance or Eat | 局面に点数を付ける | [H.py](ABC229/H.py) |
| [ABC230 A](ABC230/A.md) | AtCoder Quiz 3 | 42 回目からは 1 ずれる | [A.py](ABC230/A.py) |
| [ABC230 B](ABC230/B.md) | Triple Metre | 十分な長さを作って探す | [B.py](ABC230/B.py) |
| [ABC230 C](ABC230/C.md) | X drawing | 斜めの線の上にあるか | [C.py](ABC230/C.py) |
| [ABC230 D](ABC230/D.md) | Destroyer Takahashi | 右端の順にパンチする | [D.py](ABC230/D.py) |
| [ABC230 E](ABC230/E.md) | Fraction Floor Sum | 小さい i と小さい商に分ける | [E.py](ABC230/E.py) |
| [ABC230 F](ABC230/F.md) | Predilection | 累積和の部分列を数える | [F.py](ABC230/F.py) |
| [ABC230 G](ABC230/G.md) | GCD Permutation | 2重の包除原理 | [G.py](ABC230/G.py) |
| [ABC230 H](ABC230/H.md) | Bullion | 入れ子の袋の母関数 | [H.py](ABC230/H.py) |

## ABC231～240

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC231 A](ABC231/A.md) | Water Pressure | 割り算 | [A.py](ABC231/A.py) |
| [ABC231 B](ABC231/B.md) | Election | 一番多い名前 | [B.py](ABC231/B.py) |
| [ABC231 C](ABC231/C.md) | Counting 2 | 並べ替えて二分探索 | [C.py](ABC231/C.py) |
| [ABC231 D](ABC231/D.md) | Neighbors | 隣は2人まで、輪はだめ | [D.py](ABC231/D.py) |
| [ABC231 E](ABC231/E.md) | Minimal payments | 小さい硬貨の端数から決める | [E.py](ABC231/E.py) |
| [ABC231 F](ABC231/F.md) | Jealous Two | 並べ替えとBIT | [F.py](ABC231/F.py) |
| [ABC231 G](ABC231/G.md) | Balls in Boxes | 期待値を基本対称式で | [G.py](ABC231/G.py) |
| [ABC231 H](ABC231/H.md) | Minimum Coloring | 最小の辺カバーをマッチングに直す | [H.py](ABC231/H.py) |
| [ABC232 A](ABC232/A.md) | QQ solver | 決まった場所の文字 | [A.py](ABC232/A.py) |
| [ABC232 B](ABC232/B.md) | Caesar Cipher | ずれが全部同じか | [B.py](ABC232/B.py) |
| [ABC232 C](ABC232/C.md) | Graph Isomorphism | 番号の付け替えを全部試す | [C.py](ABC232/C.py) |
| [ABC232 D](ABC232/D.md) | Weak Takahashi | 行けるマスの一番遠い所 | [D.py](ABC232/D.py) |
| [ABC232 E](ABC232/E.md) | Rook Path | 4種類の場所にまとめる | [E.py](ABC232/E.py) |
| [ABC232 F](ABC232/F.md) | Simple Operations on Sequence | 並べ替えの順番をビットDPで | [F.py](ABC232/F.py) |
| [ABC232 G](ABC232/G.md) | Modulo Shortest Path | 輪の上を歩く辺に置きかえる | [G.py](ABC232/G.py) |
| [ABC232 H](ABC232/H.md) | King's Tour | 1列ずつ減らしていく | [H.py](ABC232/H.py) |
| [ABC233 A](ABC233/A.md) | 10yen Stamp | 足りない分を切り上げ | [A.py](ABC233/A.py) |
| [ABC233 B](ABC233/B.md) | A Reverse | 真ん中だけ逆にする | [B.py](ABC233/B.py) |
| [ABC233 C](ABC233/C.md) | Product | 積ごとの個数を数える | [C.py](ABC233/C.py) |
| [ABC233 D](ABC233/D.md) | Count Interval | 累積和の差がK | [D.py](ABC233/D.py) |
| [ABC233 E](ABC233/E.md) | Σ[k=0..10^100]floor(X／10^k) | 桁ごとに足して繰り上げる | [E.py](ABC233/E.py) |
| [ABC233 Ex](ABC233/Ex.md) | Manhattan Christmas Tree | 45度回して正方形の中を数える | [Ex.py](ABC233/Ex.py) |
| [ABC233 F](ABC233/F.md) | Swap and Sort | 葉から順に正しい数を入れる | [F.py](ABC233/F.py) |
| [ABC233 G](ABC233/G.md) | Strongest Takahashi | 空の行と列で分ける | [G.py](ABC233/G.py) |
| [ABC234 A](ABC234/A.md) | Weird Function | 関数を作る | [A.py](ABC234/A.py) |
| [ABC234 B](ABC234/B.md) | Longest Segment | 全部の組の距離 | [B.py](ABC234/B.py) |
| [ABC234 C](ABC234/C.md) | Happy New Year! | 2進数の1を2に変える | [C.py](ABC234/C.py) |
| [ABC234 D](ABC234/D.md) | Prefix K-th Max | 大きいK個だけを持つヒープ | [D.py](ABC234/D.py) |
| [ABC234 E](ABC234/E.md) | Arithmetic Number | 等差数を全部作る | [E.py](ABC234/E.py) |
| [ABC234 Ex](ABC234/Ex.md) | Enumerate Pairs | 1辺Kの箱に分ける | [Ex.py](ABC234/Ex.py) |
| [ABC234 F](ABC234/F.md) | Reordering | 文字ごとに、入れる場所を選ぶ | [F.py](ABC234/F.py) |
| [ABC234 G](ABC234/G.md) | Divide a Sequence | 最大と最小をスタックで管理 | [G.py](ABC234/G.py) |
| [ABC235 A](ABC235/A.md) | Rotate | どの位にも1回ずつ | [A.py](ABC235/A.py) |
| [ABC235 B](ABC235/B.md) | Climbing Takahashi | 高い間だけ進む | [B.py](ABC235/B.py) |
| [ABC235 C](ABC235/C.md) | The Kth Time Query | 値ごとに場所のリストを作る | [C.py](ABC235/C.py) |
| [ABC235 D](ABC235/D.md) | Multiply and Rotate | 数を頂点にしたBFS | [D.py](ABC235/D.py) |
| [ABC235 E](ABC235/E.md) | MST + 1 | 質問の辺も一緒に並べる | [E.py](ABC235/E.py) |
| [ABC235 Ex](ABC235/Ex.md) | Painting Weighted Graph | つながりの木の上のDP | [Ex.py](ABC235/Ex.py) |
| [ABC235 F](ABC235/F.md) | Variety of Digits | 使った数字の集合を持つ桁DP | [F.py](ABC235/F.py) |
| [ABC235 G](ABC235/G.md) | Gardens | 空の庭を選ぶ包除原理 | [G.py](ABC235/G.py) |
| [ABC236 A](ABC236/A.md) | chukodai | 2文字を入れかえる | [A.py](ABC236/A.py) |
| [ABC236 B](ABC236/B.md) | Who is missing? | 合計の差 | [B.py](ABC236/B.py) |
| [ABC236 C](ABC236/C.md) | Route Map | 集合で調べる | [C.py](ABC236/C.py) |
| [ABC236 D](ABC236/D.md) | Dance | 一番小さい人の相手を決める | [D.py](ABC236/D.py) |
| [ABC236 E](ABC236/E.md) | Average and Median | 答えを決めて、得点に変える | [E.py](ABC236/E.py) |
| [ABC236 Ex](ABC236/Ex.md) | Distinct Multiples | 同じ値のグループに分ける包除原理 | [Ex.py](ABC236/Ex.py) |
| [ABC236 F](ABC236/F.md) | Spices | 安い順に、新しいものだけ買う | [F.py](ABC236/F.py) |
| [ABC236 G](ABC236/G.md) | Good Vertices | min と max の行列の累乗 | [G.py](ABC236/G.py) |
| [ABC237 A](ABC237/A.md) | Not Overflow | 範囲の確認 | [A.py](ABC237/A.py) |
| [ABC237 B](ABC237/B.md) | Matrix Transposition | 行と列を入れかえる | [B.py](ABC237/B.py) |
| [ABC237 C](ABC237/C.md) | kasaka | 両端の a を数える | [C.py](ABC237/C.py) |
| [ABC237 D](ABC237/D.md) | LR insertion | 最後の数から外へ広げる | [D.py](ABC237/D.py) |
| [ABC237 E](ABC237/E.md) | Skiing | 標高差で費用をマイナスにしない | [E.py](ABC237/E.py) |
| [ABC237 Ex](ABC237/Ex.md) | Hakata | 含む・含まれるの関係と最大マッチング | [Ex.py](ABC237/Ex.py) |
| [ABC237 F](ABC237/F.md) | /LIS/ = 3 | LISの最後の値を状態に持つ | [F.py](ABC237/F.py) |
| [ABC237 G](ABC237/G.md) | Range Sort Query | Xより小さいかどうかだけを見る | [G.py](ABC237/G.py) |
| [ABC238 A](ABC238/A.md) | Exponential or Quadratic | 小さい数だけ例外 | [A.py](ABC238/A.py) |
| [ABC238 B](ABC238/B.md) | Pizza | 切れ込みの場所を並べる | [B.py](ABC238/B.py) |
| [ABC238 C](ABC238/C.md) | digitnum | 桁数ごとに等差数列の和 | [C.py](ABC238/C.py) |
| [ABC238 D](ABC238/D.md) | AND and SUM | 両方1の桁を先に引く | [D.py](ABC238/D.py) |
| [ABC238 E](ABC238/E.md) | Range Sums | 累積和を頂点にしたグラフ | [E.py](ABC238/E.py) |
| [ABC238 Ex](ABC238/Ex.md) | Removing People | 最後に除かれる人で分ける | [Ex.py](ABC238/Ex.py) |
| [ABC238 F](ABC238/F.md) | Two Exams | 選ばなかった人の最高順位 | [F.py](ABC238/F.py) |
| [ABC238 G](ABC238/G.md) | Cubic? | 状態をハッシュでくらべる | [G.py](ABC238/G.py) |
| [ABC239 A](ABC239/A.md) | Horizon | 平方根の計算 | [A.py](ABC239/A.py) |
| [ABC239 B](ABC239/B.md) | Integer Division | 小さい方への切り捨て | [B.py](ABC239/B.py) |
| [ABC239 C](ABC239/C.md) | Knight Fork | 近くの点だけ調べる | [C.py](ABC239/C.py) |
| [ABC239 D](ABC239/D.md) | Prime Sum Game | 相手がどう選んでも素数にならないか | [D.py](ABC239/D.py) |
| [ABC239 E](ABC239/E.md) | Subtree K-th Max | 上位20個だけを持って上がる | [E.py](ABC239/E.py) |
| [ABC239 Ex](ABC239/Ex.md) | Dice Product 2 | 切り捨ての割り算の値でまとめる | [Ex.py](ABC239/Ex.py) |
| [ABC239 F](ABC239/F.md) | Construct Highway | 余っている手を組み合わせる | [F.py](ABC239/F.py) |
| [ABC239 G](ABC239/G.md) | Builder Takahashi | 頂点を2つに分けて最小カット | [G.py](ABC239/G.py) |
| [ABC240 A](ABC240/A.md) | Edge Checker | 輪のとなり同士 | [A.py](ABC240/A.py) |
| [ABC240 B](ABC240/B.md) | Count Distinct Integers | 種類の数 | [B.py](ABC240/B.py) |
| [ABC240 C](ABC240/C.md) | Jumping Takahashi | 行ける場所の集合 | [C.py](ABC240/C.py) |
| [ABC240 D](ABC240/D.md) | Strange Balls | 続いた個数も一緒に積む | [D.py](ABC240/D.py) |
| [ABC240 E](ABC240/E.md) | Ranges on Tree | 葉に順に番号を付ける | [E.py](ABC240/E.py) |
| [ABC240 Ex](ABC240/Ex.md) | Sequence of Substrings | 辞書順に処理するLIS | [Ex.py](ABC240/Ex.py) |
| [ABC240 F](ABC240/F.md) | Sum Sum Max | 2次関数の頂点を調べる | [F.py](ABC240/F.py) |
| [ABC240 G](ABC240/G.md) | Teleporting Takahashi | 2次元は45度回して、3つ目は何回使うか | [G.py](ABC240/G.py) |

## ABC241～250

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC241 A](ABC241/A.md) | Digit Machine | 3回たどる | [A.py](ABC241/A.py) |
| [ABC241 B](ABC241/B.md) | Pasta | 使ったら減らす | [B.py](ABC241/B.py) |
| [ABC241 C](ABC241/C.md) | Connect 6 | 長さ6の窓の黒を数える | [C.py](ABC241/C.py) |
| [ABC241 D](ABC241/D.md) | Sequence Query | 並んだ列を保って二分探索 | [D.py](ABC241/D.py) |
| [ABC241 E](ABC241/E.md) | Putting Candies | 余りが同じになったら繰り返し | [E.py](ABC241/E.py) |
| [ABC241 Ex](ABC241/Ex.md) | Card Deck Score | 部分分数分解で係数を求める | [Ex.py](ABC241/Ex.py) |
| [ABC241 F](ABC241/F.md) | Skate | 止まれる場所だけをたどる | [F.py](ABC241/F.py) |
| [ABC241 G](ABC241/G.md) | Round Robin | 残りの試合の結果を入れかえていく | [G.py](ABC241/G.py) |
| [ABC242 A](ABC242/A.md) | T-shirt | 順位で分ける | [A.py](ABC242/A.py) |
| [ABC242 B](ABC242/B.md) | Minimize Ordering | 文字を小さい順に並べる | [B.py](ABC242/B.py) |
| [ABC242 C](ABC242/C.md) | 1111gal password | 最後の数字ごとに数えるDP | [C.py](ABC242/C.py) |
| [ABC242 D](ABC242/D.md) | ABC Transform | 親の文字をたどる | [D.py](ABC242/D.py) |
| [ABC242 E](ABC242/E.md) | (∀x∀) | 前半を26進法の数と見る | [E.py](ABC242/E.py) |
| [ABC242 Ex](ABC242/Ex.md) | Random Painting | 期待値の包除原理（min-max） | [Ex.py](ABC242/Ex.py) |
| [ABC242 F](ABC242/F.md) | Black and White Rooks | 黒が使う行と列の数を決める | [F.py](ABC242/F.py) |
| [ABC242 G](ABC242/G.md) | Range Pairing Query | Mo のアルゴリズム | [G.py](ABC242/G.py) |
| [ABC243 A](ABC243/A.md) | Shampoo | 1日分の余り | [A.py](ABC243/A.py) |
| [ABC243 B](ABC243/B.md) | Hit and Blow | 同じ場所と、違う場所 | [B.py](ABC243/B.py) |
| [ABC243 C](ABC243/C.md) | Collision 2 | 行ごとに、右向きの一番左と左向きの一番右 | [C.py](ABC243/C.py) |
| [ABC243 D](ABC243/D.md) | Moves on Binary Tree | 2進法の文字列として動かす | [D.py](ABC243/D.py) |
| [ABC243 E](ABC243/E.md) | Edge Deletion | 寄り道しても同じ長さなら消せる | [E.py](ABC243/E.py) |
| [ABC243 Ex](ABC243/Ex.md) | Builder Takahashi (Enhanced version) | ぐるっと囲む一番短い輪を数える | [Ex.py](ABC243/Ex.py) |
| [ABC243 F](ABC243/F.md) | Lottery | 何回出たかを順に決めるDP | [F.py](ABC243/F.py) |
| [ABC243 G](ABC243/G.md) | Sqrt | 2段まとめて足す | [G.py](ABC243/G.py) |
| [ABC244 A](ABC244/A.md) | Last Letter | 最後の文字 | [A.py](ABC244/A.py) |
| [ABC244 B](ABC244/B.md) | Go Straight and Turn Right | 向きを番号で持つ | [B.py](ABC244/B.py) |
| [ABC244 C](ABC244/C.md) | Yamanote Line Game | 先に言えるだけ言えば勝ち | [C.py](ABC244/C.py) |
| [ABC244 D](ABC244/D.md) | Swap Hats | 入れかえの回数の偶奇 | [D.py](ABC244/D.py) |
| [ABC244 E](ABC244/E.md) | King Bombee | 訪れた回数の偶奇も状態に | [E.py](ABC244/E.py) |
| [ABC244 Ex](ABC244/Ex.md) | Linear Maximization | 向きを並べて Li Chao Tree | [Ex.py](ABC244/Ex.py) |
| [ABC244 F](ABC244/F.md) | Shortest Good Path | 偶奇の集合と今の頂点でBFS | [F.py](ABC244/F.py) |
| [ABC244 G](ABC244/G.md) | Construct Good Path | 木を回りながら偶奇を直す | [G.py](ABC244/G.py) |
| [ABC245 A](ABC245/A.md) | Good morning | 時刻の比較 | [A.py](ABC245/A.py) |
| [ABC245 B](ABC245/B.md) | Mex | 0 から順に探す | [B.py](ABC245/B.py) |
| [ABC245 C](ABC245/C.md) | Choose Elements | 前がAだったかBだったか | [C.py](ABC245/C.py) |
| [ABC245 D](ABC245/D.md) | Polynomial division | 一番上の次数から順に割る | [D.py](ABC245/D.py) |
| [ABC245 E](ABC245/E.md) | Wrapping Chocolate | 大きいチョコから、ぎりぎりの箱に入れる | [E.py](ABC245/E.py) |
| [ABC245 Ex](ABC245/Ex.md) | Product Modulo 2 | 素数のべきごとに分ける | [Ex.py](ABC245/Ex.py) |
| [ABC245 F](ABC245/F.md) | Endless Walk | 行き止まりを順に取り除く | [F.py](ABC245/F.py) |
| [ABC245 G](ABC245/G.md) | Foreign Friends | 違う国の近い2人を覚えるダイクストラ法 | [G.py](ABC245/G.py) |
| [ABC246 A](ABC246/A.md) | Four Points | xor で残りを見つける | [A.py](ABC246/A.py) |
| [ABC246 B](ABC246/B.md) | Get Closer | 長さで割る | [B.py](ABC246/B.py) |
| [ABC246 C](ABC246/C.md) | Coupon | むだなく使える所から | [C.py](ABC246/C.py) |
| [ABC246 D](ABC246/D.md) | 2-variable Function | aを増やすとbは減る | [D.py](ABC246/D.py) |
| [ABC246 E](ABC246/E.md) | Bishop 2 | マスごとに一度だけ通るBFS | [E.py](ABC246/E.py) |
| [ABC246 Ex](ABC246/Ex.md) | 01? Queries | 3×3の行列をセグメント木に | [Ex.py](ABC246/Ex.py) |
| [ABC246 F](ABC246/F.md) | typewriter | 段の組み合わせで包除原理 | [F.py](ABC246/F.py) |
| [ABC246 G](ABC246/G.md) | Game on Tree 3 | 二分探索と、先に消しておく必要のある数 | [G.py](ABC246/G.py) |
| [ABC247 A](ABC247/A.md) | Move Right | 右に1つずらす | [A.py](ABC247/A.py) |
| [ABC247 B](ABC247/B.md) | Unique Nicknames | 自分以外に同じ名前がないか | [B.py](ABC247/B.py) |
| [ABC247 C](ABC247/C.md) | 1 2 1 3 1 2 1 | 言われた通りにつなげる | [C.py](ABC247/C.py) |
| [ABC247 D](ABC247/D.md) | Cylinder | 同じ数をまとめて持つ | [D.py](ABC247/D.py) |
| [ABC247 E](ABC247/E.md) | Max Min | 右端を決めて、最後に出た場所を見る | [E.py](ABC247/E.py) |
| [ABC247 Ex](ABC247/Ex.md) | Rearranging Problem | 入れかえの回数を多項式で数える | [Ex.py](ABC247/Ex.py) |
| [ABC247 F](ABC247/F.md) | Cards | 輪に分けて、隣り合う2つを両方外さない | [F.py](ABC247/F.py) |
| [ABC247 G](ABC247/G.md) | Dream Team | 1人ずつ増やす最小費用流 | [G.py](ABC247/G.py) |
| [ABC248 A](ABC248/A.md) | Lacked Number | 45 から引く | [A.py](ABC248/A.py) |
| [ABC248 B](ABC248/B.md) | Slimes | K倍をくり返す | [B.py](ABC248/B.py) |
| [ABC248 C](ABC248/C.md) | Dice Sum | 合計ごとに数えるDP | [C.py](ABC248/C.py) |
| [ABC248 D](ABC248/D.md) | Range Count Query | 値ごとの場所のリストで二分探索 | [D.py](ABC248/D.py) |
| [ABC248 E](ABC248/E.md) | K-colinear Line | 点ごとに方向を集計 | [E.py](ABC248/E.py) |
| [ABC248 Ex](ABC248/Ex.md) | Beautiful Subsequences | 真ん中で分けて、4つの場合に数える | [Ex.py](ABC248/Ex.py) |
| [ABC248 F](ABC248/F.md) | Keep Connect | 1列ずつ、つながり方を状態にする | [F.py](ABC248/F.py) |
| [ABC248 G](ABC248/G.md) | GCD cost on the tree | 約数ごとに木を分ける | [G.py](ABC248/G.py) |
| [ABC249 A](ABC249/A.md) | Jogging | 周期の商と余り | [A.py](ABC249/A.py) |
| [ABC249 B](ABC249/B.md) | Perfect String | 3つの条件 | [B.py](ABC249/B.py) |
| [ABC249 C](ABC249/C.md) | Just K | 選び方を全部試す | [C.py](ABC249/C.py) |
| [ABC249 D](ABC249/D.md) | Index Trio | かけ算に直して、個数で数える | [D.py](ABC249/D.py) |
| [ABC249 E](ABC249/E.md) | RLE | 元の長さと、変えた後の長さのDP | [E.py](ABC249/E.py) |
| [ABC249 Ex](ABC249/Ex.md) | Dye Color | ポテンシャルを使った期待値 | [Ex.py](ABC249/Ex.py) |
| [ABC249 F](ABC249/F.md) | Ignore Operations | 後ろから見て、無視する「代入」を決める | [F.py](ABC249/F.py) |
| [ABC249 G](ABC249/G.md) | Xor Cards | AとBをつなげて基底を作る | [G.py](ABC249/G.py) |
| [ABC250 A](ABC250/A.md) | Adjacent Squares | はしかどうかを数える | [A.py](ABC250/A.py) |
| [ABC250 B](ABC250/B.md) | Enlarged Checker Board | 番号を大きさで割る | [B.py](ABC250/B.py) |
| [ABC250 C](ABC250/C.md) | Adjacent Swaps | 数の場所を覚えておく | [C.py](ABC250/C.py) |
| [ABC250 D](ABC250/D.md) | 250-like Number | qを決めてpの個数を数える | [D.py](ABC250/D.py) |
| [ABC250 E](ABC250/E.md) | Prefix Equality | 集合をランダムな数のXORで表す | [E.py](ABC250/E.py) |
| [ABC250 Ex](ABC250/Ex.md) | Trespassing Takahashi | 一番近い家同士をつなぐ | [Ex.py](ABC250/Ex.py) |
| [ABC250 F](ABC250/F.md) | One Fourth | 片方を動かすと、もう片方も同じ向きに動く | [F.py](ABC250/F.py) |
| [ABC250 G](ABC250/G.md) | Stonks | 売った後で、買い直せることにする | [G.py](ABC250/G.py) |

## ABC251～260

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC251 A](ABC251/A.md) | Six Characters | くり返して6文字にする | [A.py](ABC251/A.py) |
| [ABC251 B](ABC251/B.md) | At Most 3 (Judge ver.) | 3つまでの組を全部試す | [B.py](ABC251/B.py) |
| [ABC251 C](ABC251/C.md) | Poem Online Judge | 初めて出た文字列だけを見る | [C.py](ABC251/C.py) |
| [ABC251 D](ABC251/D.md) | At Most 3 (Contestant ver.) | 100進法で3桁に分ける | [D.py](ABC251/D.py) |
| [ABC251 E](ABC251/E.md) | Takahashi and Animals | 輪を切って2通りのDP | [E.py](ABC251/E.py) |
| [ABC251 Ex](ABC251/Ex.md) | Fill Triangle | 二項係数を7で割った余りの累積和 | [Ex.py](ABC251/Ex.py) |
| [ABC251 F](ABC251/F.md) | Two Spanning Trees | 深さ優先探索の木と幅優先探索の木 | [F.py](ABC251/F.py) |
| [ABC251 G](ABC251/G.md) | Intersection of Polygons | 辺ごとに、一番厳しい条件だけ残す | [G.py](ABC251/G.py) |
| [ABC252 A](ABC252/A.md) | ASCII code | 番号から文字へ | [A.py](ABC252/A.py) |
| [ABC252 B](ABC252/B.md) | Takahashi's Failure | 最大のものに嫌いなものがあるか | [B.py](ABC252/B.py) |
| [ABC252 C](ABC252/C.md) | Slot Strategy | 数字ごとに、一番遅いものを見る | [C.py](ABC252/C.py) |
| [ABC252 D](ABC252/D.md) | Distinct Trio | 真ん中の値で数える | [D.py](ABC252/D.py) |
| [ABC252 E](ABC252/E.md) | Road Reduction | 最短経路の木 | [E.py](ABC252/E.py) |
| [ABC252 Ex](ABC252/Ex.md) | K-th beautiful Necklace | 半分に分けて、上のビットから決める | [Ex.py](ABC252/Ex.py) |
| [ABC252 F](ABC252/F.md) | Bread | 逆から見て、短いものからくっつける | [F.py](ABC252/F.py) |
| [ABC252 G](ABC252/G.md) | Pre-Order | 最初の部分木で切る区間DP | [G.py](ABC252/G.py) |
| [ABC253 A](ABC253/A.md) | Median? | 真ん中か | [A.py](ABC253/A.py) |
| [ABC253 B](ABC253/B.md) | Distance Between Tokens | 2つの場所の距離 | [B.py](ABC253/B.py) |
| [ABC253 C](ABC253/C.md) | Max - Min Query | 個数の辞書と、両端のヒープ | [C.py](ABC253/C.py) |
| [ABC253 D](ABC253/D.md) | FizzBuzz Sum Hard | 全体から倍数を引いて、重なりを足す | [D.py](ABC253/D.py) |
| [ABC253 E](ABC253/E.md) | Distance Sequence | 累積和で両側の合計を求める | [E.py](ABC253/E.py) |
| [ABC253 Ex](ABC253/Ex.md) | We Love Forest | 集合ごとに木と森を数える | [Ex.py](ABC253/Ex.py) |
| [ABC253 F](ABC253/F.md) | Operations on a Matrix | 書きかえた時からの増え分 | [F.py](ABC253/F.py) |
| [ABC253 G](ABC253/G.md) | Swap Many Times | 1つのxの分は「最後を先頭へ」 | [G.py](ABC253/G.py) |
| [ABC254 A](ABC254/A.md) | Last Two Digits | 下2桁 | [A.py](ABC254/A.py) |
| [ABC254 B](ABC254/B.md) | Practical Computing | 上の行から次の行を作る | [B.py](ABC254/B.py) |
| [ABC254 C](ABC254/C.md) | K Swap | K個おきのグループごとに並べ替え | [C.py](ABC254/C.py) |
| [ABC254 D](ABC254/D.md) | Together Square | 平方数を取り除いた残りが同じ | [D.py](ABC254/D.py) |
| [ABC254 E](ABC254/E.md) | Small d and k | 近くの頂点だけを調べる | [E.py](ABC254/E.py) |
| [ABC254 Ex](ABC254/Ex.md) | Multiply or Divide by 2 | 大きいものから合わせる | [Ex.py](ABC254/Ex.py) |
| [ABC254 F](ABC254/F.md) | Rectangle GCD | 差の最大公約数にする | [F.py](ABC254/F.py) |
| [ABC254 G](ABC254/G.md) | Elevators | 上へ行けるだけ行くジャンプ | [G.py](ABC254/G.py) |
| [ABC255 A](ABC255/A.md) | You should output ARC, though this is ABC. | 表から取り出す | [A.py](ABC255/A.py) |
| [ABC255 B](ABC255/B.md) | Light It Up | 一番近い明かりの、一番遠い人 | [B.py](ABC255/B.py) |
| [ABC255 C](ABC255/C.md) | ±1 Operation 1 | 等差数列の両端と、近い2つ | [C.py](ABC255/C.py) |
| [ABC255 D](ABC255/D.md) | ±1 Operation 2 | 並べ替えて累積和 | [D.py](ABC255/D.py) |
| [ABC255 E](ABC255/E.md) | Lucky Numbers | 最初の数を決めると全部決まる | [E.py](ABC255/E.py) |
| [ABC255 Ex](ABC255/Ex.md) | Range Harvest Query | 最後に収穫した日を区間で持つ | [Ex.py](ABC255/Ex.py) |
| [ABC255 F](ABC255/F.md) | Pre-order and In-order | 根を見つけて、左右に分ける | [F.py](ABC255/F.py) |
| [ABC255 G](ABC255/G.md) | Constrained Nim | 特別な山だけグランディ数を調べる | [G.py](ABC255/G.py) |
| [ABC256 A](ABC256/A.md) | 2^N | 2 の N 乗 | [A.py](ABC256/A.py) |
| [ABC256 B](ABC256/B.md) | Batters | 後ろの合計が4以上か | [B.py](ABC256/B.py) |
| [ABC256 C](ABC256/C.md) | Filling 3x3 array | 左上の4マスを決めると全部決まる | [C.py](ABC256/C.py) |
| [ABC256 D](ABC256/D.md) | Union of Interval | 並べ替えて、つながる間は伸ばす | [D.py](ABC256/D.py) |
| [ABC256 E](ABC256/E.md) | Takahashi's Anguish | 輪ごとに、一番小さい不満をがまんする | [E.py](ABC256/E.py) |
| [ABC256 Ex](ABC256/Ex.md) | I like Query Problem | 全部同じ値の区間はまとめて割る | [Ex.py](ABC256/Ex.py) |
| [ABC256 F](ABC256/F.md) | Cumulative Cumulative Cumulative Sum | 式を展開して、3つのBITに分ける | [F.py](ABC256/F.py) |
| [ABC256 G](ABC256/G.md) | Black and White Stones | 頂点の色で2×2の行列 | [G.py](ABC256/G.py) |
| [ABC257 A](ABC257/A.md) | A to Z String 2 | N 文字ずつのまとまり | [A.py](ABC257/A.py) |
| [ABC257 B](ABC257/B.md) | 1D Pawn | 動けるか確かめて動かす | [B.py](ABC257/B.py) |
| [ABC257 C](ABC257/C.md) | Robot Takahashi | 体重の順に、境目を動かす | [C.py](ABC257/C.py) |
| [ABC257 D](ABC257/D.md) | Jumping Takahashi 2 | 一番きつい1回を最小にする | [D.py](ABC257/D.py) |
| [ABC257 E](ABC257/E.md) | Addition and Multiplication 2 | 桁数を最大にしてから、上の桁を大きく | [E.py](ABC257/E.py) |
| [ABC257 Ex](ABC257/Ex.md) | Dice Sum 2 | 2次式を直線の最大値にする | [Ex.py](ABC257/Ex.py) |
| [ABC257 F](ABC257/F.md) | Teleporter Setting | 行き先未定の町を0番とする | [F.py](ABC257/F.py) |
| [ABC257 G](ABC257/G.md) | Prefix Concatenation | Zアルゴリズムと、届く範囲のジャンプ | [G.py](ABC257/G.py) |
| [ABC258 A](ABC258/A.md) | When? | 60 分をこえるか | [A.py](ABC258/A.py) |
| [ABC258 B](ABC258/B.md) | Number Box | 始まりと方向を全部試す | [B.py](ABC258/B.py) |
| [ABC258 C](ABC258/C.md) | Rotation | 文字列を動かさず、先頭の位置を動かす | [C.py](ABC258/C.py) |
| [ABC258 D](ABC258/D.md) | Trophy | どこまで進むかを決める | [D.py](ABC258/D.py) |
| [ABC258 E](ABC258/E.md) | Packing Potatoes | 次の箱の始まりをたどって、周期を見つける | [E.py](ABC258/E.py) |
| [ABC258 Ex](ABC258/Ex.md) | Odd Steps | 偶奇で分けた合計を、行列で速く進める | [Ex.py](ABC258/Ex.py) |
| [ABC258 F](ABC258/F.md) | Main Street | 大通りまでの出口を4つずつ試す | [F.py](ABC258/F.py) |
| [ABC258 G](ABC258/G.md) | Triangle | 行列の掛け算で三角形を数える | [G.py](ABC258/G.py) |
| [ABC259 A](ABC259/A.md) | Growth Record | 伸びが止まる年と比べる | [A.py](ABC259/A.py) |
| [ABC259 B](ABC259/B.md) | Counterclockwise Rotation | 回転の式 | [B.py](ABC259/B.py) |
| [ABC259 C](ABC259/C.md) | XX to XXX | 同じ文字が続く長さにまとめる | [C.py](ABC259/C.py) |
| [ABC259 D](ABC259/D.md) | Circumferences | 円を頂点、触れ合いを辺にする | [D.py](ABC259/D.py) |
| [ABC259 E](ABC259/E.md) | LCM on Whiteboard | その数だけが持つ一番大きい指数 | [E.py](ABC259/E.py) |
| [ABC259 Ex](ABC259/Ex.md) | Yet Another Path Counting | 個数が少ない数と多い数で、数え方を変える | [Ex.py](ABC259/Ex.py) |
| [ABC259 F](ABC259/F.md) | Select Edges | 子への辺を、得な順に選ぶ | [F.py](ABC259/F.py) |
| [ABC259 G](ABC259/G.md) | Grid Card Game | 両方選ぶと引かれる → 最小カット | [G.py](ABC259/G.py) |
| [ABC260 A](ABC260/A.md) | A Unique Letter | 1回だけの文字 | [A.py](ABC260/A.py) |
| [ABC260 B](ABC260/B.md) | Better Students Are Needed! | 基準を変えて3回並べる | [B.py](ABC260/B.py) |
| [ABC260 C](ABC260/C.md) | Changing Jewels | 同じ変換をレベルごとに繰り返す | [C.py](ABC260/C.py) |
| [ABC260 D](ABC260/D.md) | Draw Your Cards | 山の一番上の数を、小さい順に持つ | [D.py](ABC260/D.py) |
| [ABC260 E](ABC260/E.md) | At Least One | 左端ごとに、必要な右端を求める | [E.py](ABC260/E.py) |
| [ABC260 Ex](ABC260/Ex.md) | Colorfulness | 色の塊を数えて、指数関数の形で足す | [Ex.py](ABC260/Ex.py) |
| [ABC260 F](ABC260/F.md) | Find 4-cycle | 鳩の巣原理で、途中で必ず見つかる | [F.py](ABC260/F.py) |
| [ABC260 G](ABC260/G.md) | Scalene Triangle Area | 三角形のいもす法 | [G.py](ABC260/G.py) |

## ABC261～270

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC261 A](ABC261/A.md) | Intersection | 2つの区間の重なり | [A.py](ABC261/A.py) |
| [ABC261 B](ABC261/B.md) | Tournament Result | 正しい組を表にする | [B.py](ABC261/B.py) |
| [ABC261 C](ABC261/C.md) | NewFolder(1) | 出てきた回数を辞書で数える | [C.py](ABC261/C.py) |
| [ABC261 D](ABC261/D.md) | Flipping and Bonus | カウンタの数を状態にする | [D.py](ABC261/D.py) |
| [ABC261 E](ABC261/E.md) | Many Operations | 全部0のときと全部1のときを持つ | [E.py](ABC261/E.py) |
| [ABC261 Ex](ABC261/Ex.md) | Game on Graph | 終わりから逆向きのダイクストラ | [Ex.py](ABC261/Ex.py) |
| [ABC261 F](ABC261/F.md) | Sorting Color Balls | 全体の転倒数 − 同じ色の転倒数 | [F.py](ABC261/F.py) |
| [ABC261 G](ABC261/G.md) | Replace | 1文字が区間になる最小の費用 | [G.py](ABC261/G.py) |
| [ABC262 A](ABC262/A.md) | World Cup | 条件に合うまで増やす | [A.py](ABC262/A.py) |
| [ABC262 B](ABC262/B.md) | Triangle (Easier) | 3つの頂点を全部試す | [B.py](ABC262/B.py) |
| [ABC262 C](ABC262/C.md) | Min Max Pair | 2つの場合に分ける | [C.py](ABC262/C.py) |
| [ABC262 D](ABC262/D.md) | I Hate Non-integer Number | 選ぶ個数を先に決める | [D.py](ABC262/D.py) |
| [ABC262 E](ABC262/E.md) | Red and Blue Graph | 次数の合計の偶奇を見る | [E.py](ABC262/E.py) |
| [ABC262 Ex](ABC262/Ex.md) | Max Limited Sequence | 上限が同じ場所だけを集めて数える | [Ex.py](ABC262/Ex.py) |
| [ABC262 F](ABC262/F.md) | Erase and Rotate | 回す場合と回さない場合をくらべる | [F.py](ABC262/F.py) |
| [ABC262 G](ABC262/G.md) | LIS with Stack | 値の範囲も持つ区間DP | [G.py](ABC262/G.py) |
| [ABC263 A](ABC263/A.md) | Full House | 個数の並びを見る | [A.py](ABC263/A.py) |
| [ABC263 B](ABC263/B.md) | Ancestor | 親をたどる | [B.py](ABC263/B.py) |
| [ABC263 C](ABC263/C.md) | Monotonically Increasing | 組み合わせを順番に作る | [C.py](ABC263/C.py) |
| [ABC263 D](ABC263/D.md) | Left Right Operation | 左から、右からの最小を合わせる | [D.py](ABC263/D.py) |
| [ABC263 E](ABC263/E.md) | Sugoroku 3 | 自分にもどる分を移項する | [E.py](ABC263/E.py) |
| [ABC263 Ex](ABC263/Ex.md) | Intersection 2 | 円の中で交わる弦を数える | [Ex.py](ABC263/Ex.py) |
| [ABC263 F](ABC263/F.md) | Tournament | 勝ち残る人が何回勝つかを状態にする | [F.py](ABC263/F.py) |
| [ABC263 G](ABC263/G.md) | Erasing Prime Pairs | 1をできるだけ使わない最大流 | [G.py](ABC263/G.py) |
| [ABC264 A](ABC264/A.md) | "atcoder".substr() | 部分文字列 | [A.py](ABC264/A.py) |
| [ABC264 B](ABC264/B.md) | Nice Grid | 中心からの距離で決まる | [B.py](ABC264/B.py) |
| [ABC264 C](ABC264/C.md) | Matrix Reducing | 残す行と列を全部試す | [C.py](ABC264/C.py) |
| [ABC264 D](ABC264/D.md) | "redocta".swap(i,i+1) | 隣の入れかえの回数は転倒数 | [D.py](ABC264/D.py) |
| [ABC264 E](ABC264/E.md) | Blackout 2 | 逆から見ると、つなぐだけ | [E.py](ABC264/E.py) |
| [ABC264 Ex](ABC264/Ex.md) | Perfect Binary Tree | 新しい葉から、上へ上へと更新する | [Ex.py](ABC264/Ex.py) |
| [ABC264 F](ABC264/F.md) | Monochromatic Path | 行と列を反転したかを状態にする | [F.py](ABC264/F.py) |
| [ABC264 G](ABC264/G.md) | String Fair | 最後の2文字を頂点にした最長の道 | [G.py](ABC264/G.py) |
| [ABC265 A](ABC265/A.md) | Apple | 3個まとめる方が得か | [A.py](ABC265/A.py) |
| [ABC265 B](ABC265/B.md) | Explore | 部屋を順に進む | [B.py](ABC265/B.py) |
| [ABC265 C](ABC265/C.md) | Belt Conveyor | 同じマスにもどったら無限ループ | [C.py](ABC265/C.py) |
| [ABC265 D](ABC265/D.md) | Iroha and Haiku (New ABC Edition) | 累積和を集合に入れて探す | [D.py](ABC265/D.py) |
| [ABC265 E](ABC265/E.md) | Warp | 3種類の回数で場所が決まる | [E.py](ABC265/E.py) |
| [ABC265 Ex](ABC265/Ex.md) | No-capture Lance Game | 有利さの数と、山崩しに分ける | [Ex.py](ABC265/Ex.py) |
| [ABC265 F](ABC265/F.md) | Manhattan Cafe | 斜めの累積和で速くする | [F.py](ABC265/F.py) |
| [ABC265 G](ABC265/G.md) | 012 Inversion | 質問をまとめて処理し、区間を短くする | [G.py](ABC265/G.py) |
| [ABC266 A](ABC266/A.md) | Middle  Letter | 真ん中の文字 | [A.py](ABC266/A.py) |
| [ABC266 B](ABC266/B.md) | Modulo Number | Python の余り | [B.py](ABC266/B.py) |
| [ABC266 C](ABC266/C.md) | Convex Quadrilateral | 全部の角で左に曲がるか | [C.py](ABC266/C.py) |
| [ABC266 D](ABC266/D.md) | Snuke Panic (1D) | 時刻と場所の表 | [D.py](ABC266/D.py) |
| [ABC266 E](ABC266/E.md) | Throwing the Die | 残り回数が少ない方から考える | [E.py](ABC266/E.py) |
| [ABC266 Ex](ABC266/Ex.md) | Snuke Panic (2D) | 3つの条件の順番に並ぶ最大の鎖 | [Ex.py](ABC266/Ex.py) |
| [ABC266 F](ABC266/F.md) | Well-defined Path Queries on a Namori | 輪を通るかどうか | [F.py](ABC266/F.py) |
| [ABC266 G](ABC266/G.md) | Yet Another RGB Sequence | RGをまとめて、残りのRを入れる場所を数える | [G.py](ABC266/G.py) |
| [ABC267 A](ABC267/A.md) | Saturday | 表で数える | [A.py](ABC267/A.py) |
| [ABC267 B](ABC267/B.md) | Split? | 列ごとにまとめて見る | [B.py](ABC267/B.py) |
| [ABC267 C](ABC267/C.md) | Index × A(Continuous ver.) | 1つずらしたときの変化だけ計算する | [C.py](ABC267/C.py) |
| [ABC267 D](ABC267/D.md) | Index × A(Not Continuous ver.) | 選んだ個数を状態にする | [D.py](ABC267/D.py) |
| [ABC267 E](ABC267/E.md) | Erasing Vertices 2 | 今、一番安いものから消す | [E.py](ABC267/E.py) |
| [ABC267 Ex](ABC267/Ex.md) | Odd Sum | 偶数個と奇数個を、±1で分ける | [Ex.py](ABC267/Ex.py) |
| [ABC267 F](ABC267/F.md) | Exactly K Steps | 一番遠い頂点は直径の端 | [F.py](ABC267/F.py) |
| [ABC267 G](ABC267/G.md) | Increasing K Times | 小さい順に1つずつはさみ込む | [G.py](ABC267/G.py) |
| [ABC268 A](ABC268/A.md) | Five Integers | 種類の数 | [A.py](ABC268/A.py) |
| [ABC268 B](ABC268/B.md) | Prefix? | 先頭が一致するか | [B.py](ABC268/B.py) |
| [ABC268 C](ABC268/C.md) | Chinese Restaurant | 料理ごとに、喜ぶ回し方に投票する | [C.py](ABC268/C.py) |
| [ABC268 D](ABC268/D.md) | Unique Username | 候補を順に作り、使われていないものを探す | [D.py](ABC268/D.py) |
| [ABC268 E](ABC268/E.md) | Chinese Restaurant (Three-Star Version) | 1つ回したときの増え方を数える | [E.py](ABC268/E.py) |
| [ABC268 Ex](ABC268/Ex.md) | Taboo | 見つけたらすぐに最後の文字を消す | [Ex.py](ABC268/Ex.py) |
| [ABC268 F](ABC268/F.md) | Best Concatenation | 隣同士の入れかえから並べる順番を決める | [F.py](ABC268/F.py) |
| [ABC268 G](ABC268/G.md) | Random Student ID | どちらが先かは半々 | [G.py](ABC268/G.py) |
| [ABC269 A](ABC269/A.md) | Anyway Takahashi | 計算と決まった文字 | [A.py](ABC269/A.py) |
| [ABC269 B](ABC269/B.md) | Rectangle Detection | # の場所の最小と最大 | [B.py](ABC269/B.py) |
| [ABC269 C](ABC269/C.md) | Submask | 立っているビットの部分集合 | [C.py](ABC269/C.py) |
| [ABC269 D](ABC269/D.md) | Do use hexagon grid | 6方向の幅優先探索 | [D.py](ABC269/D.py) |
| [ABC269 E](ABC269/E.md) | Last Rook | 行と列を別々に二分探索 | [E.py](ABC269/E.py) |
| [ABC269 Ex](ABC269/Ex.md) | Antichain | 重い道に分けて、多項式を分割統治で合成する | [Ex.py](ABC269/Ex.py) |
| [ABC269 F](ABC269/F.md) | Numbered Checker | 奇数行と偶数行に分けて等差数列 | [F.py](ABC269/F.py) |
| [ABC269 G](ABC269/G.md) | Reversible Cards 2 | 差の種類は少ない | [G.py](ABC269/G.py) |
| [ABC270 A](ABC270/A.md) | 1-2-4 Test | ビットごとの or | [A.py](ABC270/A.py) |
| [ABC270 B](ABC270/B.md) | Hammer | 壁の向きをそろえる | [B.py](ABC270/B.py) |
| [ABC270 C](ABC270/C.md) | Simple path | 終点からの親をたどる | [C.py](ABC270/C.py) |
| [ABC270 D](ABC270/D.md) | Stones | 相手が取る分を引く | [D.py](ABC270/D.py) |
| [ABC270 E](ABC270/E.md) | Apple Baskets on Circle | 何周できるかを二分探索 | [E.py](ABC270/E.py) |
| [ABC270 Ex](ABC270/Ex.md) | add 1 | 最後の数回だけを見て、期待値を求める | [Ex.py](ABC270/Ex.py) |
| [ABC270 F](ABC270/F.md) | Transportation | 空港と港を頂点にして最小全域木 | [F.py](ABC270/F.py) |
| [ABC270 G](ABC270/G.md) | Sequence in mod P | 動かない点をもとにして、累乗の問題にする | [G.py](ABC270/G.py) |

## ABC271～280

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC271 A](ABC271/A.md) | 484558 | 2桁の16進数 | [A.py](ABC271/A.py) |
| [ABC271 B](ABC271/B.md) | Maintain Multiple Sequences | 数列のリスト | [B.py](ABC271/B.py) |
| [ABC271 C](ABC271/C.md) | Manga | 何巻まで読めるかを二分探索 | [C.py](ABC271/C.py) |
| [ABC271 D](ABC271/D.md) | Flip and Adjust | できる合計を1枚ずつ記録する | [D.py](ABC271/D.py) |
| [ABC271 E](ABC271/E.md) | Subsequence Path | 道を順に見て、使うか使わないか | [E.py](ABC271/E.py) |
| [ABC271 Ex](ABC271/Ex.md) | General General | 主に使う2方向と、余りの1手 | [Ex.py](ABC271/Ex.py) |
| [ABC271 F](ABC271/F.md) | XOR on Grid Path | 真ん中の斜めの線で出会う | [F.py](ABC271/F.py) |
| [ABC271 G](ABC271/G.md) | Access Counter | 最後にアクセスがあった時刻を状態にする | [G.py](ABC271/G.py) |
| [ABC272 A](ABC272/A.md) | Integer Sum | 合計 | [A.py](ABC272/A.py) |
| [ABC272 B](ABC272/B.md) | Everyone is Friends | 会った組に印をつける | [B.py](ABC272/B.py) |
| [ABC272 C](ABC272/C.md) | Max Even | 偶数同士か、奇数同士 | [C.py](ABC272/C.py) |
| [ABC272 D](ABC272/D.md) | Root M Leaper | 動ける向きを先に全部求める | [D.py](ABC272/D.py) |
| [ABC272 E](ABC272/E.md) | Add and Mex | 役に立つ時刻だけを調べる | [E.py](ABC272/E.py) |
| [ABC272 Ex](ABC272/Ex.md) | Flipping Coins 2 | 階段の形の盤にルークを置く数え方 | [Ex.py](ABC272/Ex.py) |
| [ABC272 F](ABC272/F.md) | Two Strings | 回した文字列を、2倍ずつの長さで順位付けする | [F.py](ABC272/F.py) |
| [ABC272 G](ABC272/G.md) | Yet Another mod M | ランダムに2つ選ぶと、当たる確率が高い | [G.py](ABC272/G.py) |
| [ABC273 A](ABC273/A.md) | A Recursive Function | 階乗 | [A.py](ABC273/A.py) |
| [ABC273 B](ABC273/B.md) | Broken Rounding | 下の位から順に四捨五入 | [B.py](ABC273/B.py) |
| [ABC273 C](ABC273/C.md) | (K+1)-th Largest Number | 種類ごとの個数を大きい順に | [C.py](ABC273/C.py) |
| [ABC273 D](ABC273/D.md) | LRUD Instructions | 行ごと・列ごとの壁を二分探索 | [D.py](ABC273/D.py) |
| [ABC273 E](ABC273/E.md) | Notebook | 数列を木の頂点で表す | [E.py](ABC273/E.py) |
| [ABC273 Ex](ABC273/Ex.md) | Inv(0,1)ving Insert(1,0)n | 分数の木の道を、最後に通った時刻で塗る | [Ex.py](ABC273/Ex.py) |
| [ABC273 F](ABC273/F.md) | Hammer 2 | 行ける範囲を左右に広げる区間DP | [F.py](ABC273/F.py) |
| [ABC273 G](ABC273/G.md) | Row Column Sums 2 | 2のマスの重みを直して数える | [G.py](ABC273/G.py) |
| [ABC274 A](ABC274/A.md) | Batting Average | 小数第3位まで | [A.py](ABC274/A.py) |
| [ABC274 B](ABC274/B.md) | Line Sensor | 列ごとに数える | [B.py](ABC274/B.py) |
| [ABC274 C](ABC274/C.md) | Ameba | 親より1つ深い | [C.py](ABC274/C.py) |
| [ABC274 D](ABC274/D.md) | Robot Arms 2 | 横と縦を別々に考える | [D.py](ABC274/D.py) |
| [ABC274 E](ABC274/E.md) | Booster | 訪れた場所の集合と速さ | [E.py](ABC274/E.py) |
| [ABC274 Ex](ABC274/Ex.md) | XOR Sum of Arrays | XORと相性の良いハッシュ | [Ex.py](ABC274/Ex.py) |
| [ABC274 F](ABC274/F.md) | Fishing | 一番左の魚を決める | [F.py](ABC274/F.py) |
| [ABC274 G](ABC274/G.md) | Security Camera 3 | 縦の列か横の列のどちらかで見る | [G.py](ABC274/G.py) |
| [ABC275 A](ABC275/A.md) | Find Takahashi | 最大の番号 | [A.py](ABC275/A.py) |
| [ABC275 B](ABC275/B.md) | ABC-DEF | 大きい整数の余り | [B.py](ABC275/B.py) |
| [ABC275 C](ABC275/C.md) | Counting Squares | 1つの辺を決めると、残りが決まる | [C.py](ABC275/C.py) |
| [ABC275 D](ABC275/D.md) | Yet Another Recursive Function | 同じ値を2回計算しない | [D.py](ABC275/D.py) |
| [ABC275 E](ABC275/E.md) | Sugoroku 4 | ゴールした後は動かない | [E.py](ABC275/E.py) |
| [ABC275 Ex](ABC275/Ex.md) | Monster | 折れ線の傾きをヒープで持つ | [Ex.py](ABC275/Ex.py) |
| [ABC275 F](ABC275/F.md) | Erase Subarrays | 最後の数を残したかどうか | [F.py](ABC275/F.py) |
| [ABC275 G](ABC275/G.md) | Infinite Knapsack | 重さと体積の値段を決める | [G.py](ABC275/G.py) |
| [ABC276 A](ABC276/A.md) | Rightmost | 右から探す | [A.py](ABC276/A.py) |
| [ABC276 B](ABC276/B.md) | Adjacency List | つながりのリスト | [B.py](ABC276/B.py) |
| [ABC276 C](ABC276/C.md) | Previous Permutation | 後ろから、下がる場所を探す | [C.py](ABC276/C.py) |
| [ABC276 D](ABC276/D.md) | Divide by 2 or 3 | 最大公約数まで割る | [D.py](ABC276/D.py) |
| [ABC276 E](ABC276/E.md) | Round Trip | 始点の隣同士がつながっているか | [E.py](ABC276/E.py) |
| [ABC276 Ex](ABC276/Ex.md) | Construct a Matrix | 0になる条件と、1か2かの条件を分ける | [Ex.py](ABC276/Ex.py) |
| [ABC276 F](ABC276/F.md) | Double Chance | 1枚増えたときの、最大値の合計の変化 | [F.py](ABC276/F.py) |
| [ABC276 G](ABC276/G.md) | Count Sequences | 3で割った余りの変化を、差に直す | [G.py](ABC276/G.py) |
| [ABC277 A](ABC277/A.md) | ^{-1} | 値の場所を探す | [A.py](ABC277/A.py) |
| [ABC277 B](ABC277/B.md) | Playing Cards Validation | 3つの条件を順に | [B.py](ABC277/B.py) |
| [ABC277 C](ABC277/C.md) | Ladder Takahashi | はしごをたどって行ける階を全部調べる | [C.py](ABC277/C.py) |
| [ABC277 D](ABC277/D.md) | Takahashi's Solitaire | 続いた数のかたまりを1つ出す | [D.py](ABC277/D.py) |
| [ABC277 E](ABC277/E.md) | Crystal Switches | スイッチの状態で頂点を2倍にする | [E.py](ABC277/E.py) |
| [ABC277 Ex](ABC277/Ex.md) | Constrained Sums | 範囲をせばめながら、2つの選び方を同時に試す | [Ex.py](ABC277/Ex.py) |
| [ABC277 F](ABC277/F.md) | Sorting a Matrix | 行と列は別々に考えられる | [F.py](ABC277/F.py) |
| [ABC277 G](ABC277/G.md) | Random Walk to Millionaire | 人数・合計・2乗の合計だけを持つ | [G.py](ABC277/G.py) |
| [ABC278 A](ABC278/A.md) | Shift | 先頭を消して 0 を足す | [A.py](ABC278/A.py) |
| [ABC278 B](ABC278/B.md) | Misjudge the Time | 1分ずつ進めて調べる | [B.py](ABC278/B.py) |
| [ABC278 C](ABC278/C.md) | FF | 組をまとめて集合に入れる | [C.py](ABC278/C.py) |
| [ABC278 D](ABC278/D.md) | All Assign Point Add | 全部を変える代わりに、基準の値を覚える | [D.py](ABC278/D.py) |
| [ABC278 E](ABC278/E.md) | Grid Filling | 数字ごとの一番外側の長方形 | [E.py](ABC278/E.py) |
| [ABC278 Ex](ABC278/Ex.md) | make 1 | 1を作れないように選ぶ列を数える | [Ex.py](ABC278/Ex.py) |
| [ABC278 F](ABC278/F.md) | Shiritori | 使った単語の集合で勝ち負けを決める | [F.py](ABC278/F.py) |
| [ABC278 G](ABC278/G.md) | Generalized Subtraction Game | 真ん中を取って、まねをする | [G.py](ABC278/G.py) |
| [ABC279 A](ABC279/A.md) | wwwvvvvvv | v は1つ、w は2つ | [A.py](ABC279/A.py) |
| [ABC279 B](ABC279/B.md) | LOOKUP | 部分文字列か | [B.py](ABC279/B.py) |
| [ABC279 C](ABC279/C.md) | RANDOM | 列を並べ替えてくらべる | [C.py](ABC279/C.py) |
| [ABC279 D](ABC279/D.md) | Freefall | 谷の底の近くだけを調べる | [D.py](ABC279/D.py) |
| [ABC279 E](ABC279/E.md) | Cheating Amidakuji | 上からの場所と、下からの行き先を合わせる | [E.py](ABC279/E.py) |
| [ABC279 Ex](ABC279/Ex.md) | Sum of Prod of Min | 五角数定理で、ほとんどの項が消える | [Ex.py](ABC279/Ex.py) |
| [ABC279 F](ABC279/F.md) | BOX | 箱にグループの代表を入れる | [F.py](ABC279/F.py) |
| [ABC279 G](ABC279/G.md) | At Most 2 Colors | 直前が1色か2色かで分ける | [G.py](ABC279/G.py) |
| [ABC280 A](ABC280/A.md) | Pawn on a Grid | # を数える | [A.py](ABC280/A.py) |
| [ABC280 B](ABC280/B.md) | Inverse Prefix Sum | となりとの差を取る | [B.py](ABC280/B.py) |
| [ABC280 C](ABC280/C.md) | Extra Character | 最初に違う場所 | [C.py](ABC280/C.py) |
| [ABC280 D](ABC280/D.md) | Factorial and Multiple | 素因数ごとに必要な大きさを求める | [D.py](ABC280/D.py) |
| [ABC280 E](ABC280/E.md) | Critical Hit | 1回攻撃した後の期待値から | [E.py](ABC280/E.py) |
| [ABC280 Ex](ABC280/Ex.md) | Substring Sort | 接尾辞の順に、部分文字列をまとめて並べる | [Ex.py](ABC280/Ex.py) |
| [ABC280 F](ABC280/F.md) | Pay or Receive | 街に高さを付ける | [F.py](ABC280/F.py) |
| [ABC280 G](ABC280/G.md) | Do Use Hexagon Grid 2 | 3つの向きの、一番小さい点を決める | [G.py](ABC280/G.py) |

## ABC281～290

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC281 A](ABC281/A.md) | Count Down | 逆に数える | [A.py](ABC281/A.py) |
| [ABC281 B](ABC281/B.md) | Sandwich Number | 形を順に調べる | [B.py](ABC281/B.py) |
| [ABC281 C](ABC281/C.md) | Circular Playlist | 1周の長さで割る | [C.py](ABC281/C.py) |
| [ABC281 D](ABC281/D.md) | Max Multiple | 個数と余りを状態にする | [D.py](ABC281/D.py) |
| [ABC281 E](ABC281/E.md) | Least Elements | 小さい方から K 個の合計を木で求める | [E.py](ABC281/E.py) |
| [ABC281 Ex](ABC281/Ex.md) | Alchemy | 前の結果を使う多項式の積を、半分ずつ計算する | [Ex.py](ABC281/Ex.py) |
| [ABC281 F](ABC281/F.md) | Xor Minimization | 上のビットから順に、2つに分ける | [F.py](ABC281/F.py) |
| [ABC281 G](ABC281/G.md) | Farthest City | 距離ごとの層を1つずつ増やす | [G.py](ABC281/G.py) |
| [ABC282 A](ABC282/A.md) | Generalized ABC | 先頭から K 文字 | [A.py](ABC282/A.py) |
| [ABC282 B](ABC282/B.md) | Let's Get a Perfect Score | 2人の組を全部試す | [B.py](ABC282/B.py) |
| [ABC282 C](ABC282/C.md) | String Delimiter | 「"」を数えて、内側か外側か | [C.py](ABC282/C.py) |
| [ABC282 D](ABC282/D.md) | Make Bipartite 2 | つなぐと二部グラフでなくなる組を除く | [D.py](ABC282/D.py) |
| [ABC282 E](ABC282/E.md) | Choose Two and Eat One | 取り出した2つを辺でつなぐ | [E.py](ABC282/E.py) |
| [ABC282 Ex](ABC282/Ex.md) | Min + Sum | 一番小さい場所で分けて、短い方だけを試す | [Ex.py](ABC282/Ex.py) |
| [ABC282 F](ABC282/F.md) | Union of Two Sets | 2のべき乗の長さの区間を全部用意する | [F.py](ABC282/F.py) |
| [ABC282 G](ABC282/G.md) | Similar Permutation | 後ろに1つ足して、順位で考える | [G.py](ABC282/G.py) |
| [ABC283 A](ABC283/A.md) | Power | A の B 乗 | [A.py](ABC283/A.py) |
| [ABC283 B](ABC283/B.md) | First Query Problem | 命令ごとに分ける | [B.py](ABC283/B.py) |
| [ABC283 C](ABC283/C.md) | Cash Register | 0を2つずつまとめる | [C.py](ABC283/C.py) |
| [ABC283 D](ABC283/D.md) | Scope | かっこの始まりからのボールを取り出す | [D.py](ABC283/D.py) |
| [ABC283 E](ABC283/E.md) | Don't Isolate Elements | 前の行と今の行の反転を状態にする | [E.py](ABC283/E.py) |
| [ABC283 Ex](ABC283/Ex.md) | Popcount Sum | 1の個数を、割り算の和に直す | [Ex.py](ABC283/Ex.py) |
| [ABC283 F](ABC283/F.md) | Permutation Distance | 近い番号から調べて、打ち切る | [F.py](ABC283/F.py) |
| [ABC283 G](ABC283/G.md) | Partial Xor Enumeration | 作れる数を2進法のように並べる | [G.py](ABC283/G.py) |
| [ABC284 A](ABC284/A.md) | Sequence of Strings | 逆の順に出力 | [A.py](ABC284/A.py) |
| [ABC284 B](ABC284/B.md) | Multi Test Cases | テストケースが何個もある | [B.py](ABC284/B.py) |
| [ABC284 C](ABC284/C.md) | Count Connected Components | つながりの個数を数える | [C.py](ABC284/C.py) |
| [ABC284 D](ABC284/D.md) | Happy New Year 2023 | 小さい方の素数を探す | [D.py](ABC284/D.py) |
| [ABC284 E](ABC284/E.md) | Count Simple Paths | 数えすぎる前に止める | [E.py](ABC284/E.py) |
| [ABC284 Ex](ABC284/Ex.md) | Count Unlabeled Graphs | 並べ替えても変わらないものを数える | [Ex.py](ABC284/Ex.py) |
| [ABC284 F](ABC284/F.md) | ABCBAC | 後ろ半分を逆にすると、回転になる | [F.py](ABC284/F.py) |
| [ABC284 G](ABC284/G.md) | Only Once | 輪に入るまでの長さを数える | [G.py](ABC284/G.py) |
| [ABC285 A](ABC285/A.md) | Edge Checker 2 | 親の番号は半分 | [A.py](ABC285/A.py) |
| [ABC285 B](ABC285/B.md) | Longest Uncommon Prefix | ずらしてくらべる | [B.py](ABC285/B.py) |
| [ABC285 C](ABC285/C.md) | abc285_brutmhyhiizp | 26進法のように考える | [C.py](ABC285/C.py) |
| [ABC285 D](ABC285/D.md) | Change Usernames | 名前の変更に輪があるか | [D.py](ABC285/D.py) |
| [ABC285 E](ABC285/E.md) | Work or Rest | 休日と休日の間でまとめる | [E.py](ABC285/E.py) |
| [ABC285 Ex](ABC285/Ex.md) | Avoid Square Number | 平方数になる場所を決めて、引いたり足したりする | [Ex.py](ABC285/Ex.py) |
| [ABC285 F](ABC285/F.md) | Substring of Sorted String | 文字ごとの個数を、大きな整数1つにまとめる | [F.py](ABC285/F.py) |
| [ABC285 G](ABC285/G.md) | Tatami | 片側ずつマッチングを調べる | [G.py](ABC285/G.py) |
| [ABC286 A](ABC286/A.md) | Range Swap | 2つの部分を入れかえる | [A.py](ABC286/A.py) |
| [ABC286 B](ABC286/B.md) | Cat | 文字列の置きかえ | [B.py](ABC286/B.py) |
| [ABC286 C](ABC286/C.md) | Rotate and Palindrome | 回す回数を全部試す | [C.py](ABC286/C.py) |
| [ABC286 D](ABC286/D.md) | Money in Hand | 払える金額の集合 | [D.py](ABC286/D.py) |
| [ABC286 E](ABC286/E.md) | Souvenir | 2つの値を1つの数にまとめる | [E.py](ABC286/E.py) |
| [ABC286 Ex](ABC286/Ex.md) | Don't Swim | 2点も入れて、輪ゴムをかける | [Ex.py](ABC286/Ex.py) |
| [ABC286 F](ABC286/F.md) | Guess The Number 2 | 長さの違う輪を並べて、余りから当てる | [F.py](ABC286/F.py) |
| [ABC286 G](ABC286/G.md) | Unique Walk | 何度でも通れる辺は、つぶしてしまう | [G.py](ABC286/G.py) |
| [ABC287 A](ABC287/A.md) | Majority | 過半数 | [A.py](ABC287/A.py) |
| [ABC287 B](ABC287/B.md) | Postal Card | 後ろの3文字を集合で探す | [B.py](ABC287/B.py) |
| [ABC287 C](ABC287/C.md) | Path Graph? | 一本道の条件 | [C.py](ABC287/C.py) |
| [ABC287 D](ABC287/D.md) | Match or Not | 前からの一致と、後ろからの一致 | [D.py](ABC287/D.py) |
| [ABC287 E](ABC287/E.md) | Karuta | 辞書順に並べると、似たものが隣に来る | [E.py](ABC287/E.py) |
| [ABC287 Ex](ABC287/Ex.md) | Directed Graph and Query | 通れる頂点を小さい番号から増やす | [Ex.py](ABC287/Ex.py) |
| [ABC287 F](ABC287/F.md) | Components | 頂点を選ぶかどうかで、かたまりの数を数える | [F.py](ABC287/F.py) |
| [ABC287 G](ABC287/G.md) | Balance Update Query | 得点の順に並べた木で、大きい方から取る | [G.py](ABC287/G.py) |
| [ABC288 A](ABC288/A.md) | Many A+B Problems | N 回足し算する | [A.py](ABC288/A.py) |
| [ABC288 B](ABC288/B.md) | Qualification Contest | 上位を取って並べる | [B.py](ABC288/B.py) |
| [ABC288 C](ABC288/C.md) | Don’t be cycle | つないでも、つながりが増えない辺 | [C.py](ABC288/C.py) |
| [ABC288 D](ABC288/D.md) | Range Add Query | 番号を K で割った余りごとの合計 | [D.py](ABC288/D.py) |
| [ABC288 E](ABC288/E.md) | Wish List | 何個買ったかで、選べる値段が決まる | [E.py](ABC288/E.py) |
| [ABC288 Ex](ABC288/Ex.md) | A Nameless Counting Problem | 1つ選んで、同じ数を何個か取り除く | [Ex.py](ABC288/Ex.py) |
| [ABC288 F](ABC288/F.md) | Integer Division | 最後の区切りの場所の合計を持つ | [F.py](ABC288/F.py) |
| [ABC288 G](ABC288/G.md) | 3^N Minesweeper | 1つの桁ずつ、元にもどす | [G.py](ABC288/G.py) |
| [ABC289 A](ABC289/A.md) | flip | 0 と 1 を入れかえる | [A.py](ABC289/A.py) |
| [ABC289 B](ABC289/B.md) | レ | つながった部分を逆に読む | [B.py](ABC289/B.py) |
| [ABC289 C](ABC289/C.md) | Coverage | 集合の選び方を全部試す | [C.py](ABC289/C.py) |
| [ABC289 D](ABC289/D.md) | Step Up Robot | 行ける段を順に調べる | [D.py](ABC289/D.py) |
| [ABC289 E](ABC289/E.md) | Swap Places | 2人の場所の組を1つの頂点と見る | [E.py](ABC289/E.py) |
| [ABC289 Ex](ABC289/Ex.md) | Trio | 「会う」から「初めて会う」を割り算で求める | [Ex.py](ABC289/Ex.py) |
| [ABC289 F](ABC289/F.md) | Teleporter Takahashi | 2回反転すると、まっすぐ動く | [F.py](ABC289/F.py) |
| [ABC289 G](ABC289/G.md) | Shopping in AtCoder store | 買う人数ごとの直線の、一番上を見る | [G.py](ABC289/G.py) |
| [ABC290 A](ABC290/A.md) | Contest Result | 解いた問題の点を足す | [A.py](ABC290/A.py) |
| [ABC290 B](ABC290/B.md) | Qual B | 先着 K 人 | [B.py](ABC290/B.py) |
| [ABC290 C](ABC290/C.md) | Max MEX | 0, 1, 2, … と順に集める | [C.py](ABC290/C.py) |
| [ABC290 D](ABC290/D.md) | Marking | 1周するごとに、1つずれる | [D.py](ABC290/D.py) |
| [ABC290 E](ABC290/E.md) | Make it Palindrome | 左右の組ごとに、何回出てくるかを数える | [E.py](ABC290/E.py) |
| [ABC290 Ex](ABC290/Ex.md) | Bow Meow Optimization | 重みの小さい順に、外側から左右に置く | [Ex.py](ABC290/Ex.py) |
| [ABC290 F](ABC290/F.md) | Maximum Diameter | 長くしたい木は、一本道に葉を付ける | [F.py](ABC290/F.py) |
| [ABC290 G](ABC290/G.md) | Edge Elimination | 使う部分木を決めて、大きい部分木から切り離す | [G.py](ABC290/G.py) |

## ABC291～300

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC291 A](ABC291/A.md) | camel Case | 大文字の場所 | [A.py](ABC291/A.py) |
| [ABC291 B](ABC291/B.md) | Trimmed Mean | 並べて真ん中を取る | [B.py](ABC291/B.py) |
| [ABC291 C](ABC291/C.md) | LRUD Instructions 2 | 通った場所を集合に入れる | [C.py](ABC291/C.py) |
| [ABC291 D](ABC291/D.md) | Flip Cards | 直前のカードの向きだけを覚える | [D.py](ABC291/D.py) |
| [ABC291 E](ABC291/E.md) | Find Permutation | 順番が1つに決まるか | [E.py](ABC291/E.py) |
| [ABC291 Ex](ABC291/Ex.md) | Balanced Tree | 重心で分けていくと、つり合う木になる | [Ex.py](ABC291/Ex.py) |
| [ABC291 F](ABC291/F.md) | Teleporter and Closed off | 都市 k を飛びこえる移動を1回選ぶ | [F.py](ABC291/F.py) |
| [ABC291 G](ABC291/G.md) | OR Sum | ビットごとに、重なりをまとめて数える | [G.py](ABC291/G.py) |
| [ABC292 A](ABC292/A.md) | CAPS LOCK | 大文字に変える | [A.py](ABC292/A.py) |
| [ABC292 B](ABC292/B.md) | Yellow and Red Card | 赤は黄色2枚分 | [B.py](ABC292/B.py) |
| [ABC292 C](ABC292/C.md) | Four Variables | 約数の個数を先に求める | [C.py](ABC292/C.py) |
| [ABC292 D](ABC292/D.md) | Unicyclic Components | かたまりごとに、頂点と辺を数える | [D.py](ABC292/D.py) |
| [ABC292 E](ABC292/E.md) | Transitivity | 行ける所には、全部矢印を付ける | [E.py](ABC292/E.py) |
| [ABC292 Ex](ABC292/Ex.md) | Rating Estimator | 平均が B 以上になる最初の場所を、木の上で探す | [Ex.py](ABC292/Ex.py) |
| [ABC292 F](ABC292/F.md) | Regular Triangle Inside a Rectangle | 傾けた正三角形の幅と高さ | [F.py](ABC292/F.py) |
| [ABC292 G](ABC292/G.md) | Count Strictly Increasing Sequences | 上の桁の数字で、行をグループに分ける | [G.py](ABC292/G.py) |
| [ABC293 A](ABC293/A.md) | Swap Odd and Even | 2文字ずつ入れかえる | [A.py](ABC293/A.py) |
| [ABC293 B](ABC293/B.md) | Call the ID Number | 呼ばれた印をつける | [B.py](ABC293/B.py) |
| [ABC293 C](ABC293/C.md) | Make Takahashi Happy | 道を全部試す | [C.py](ABC293/C.py) |
| [ABC293 D](ABC293/D.md) | Tying Rope | 輪なら、ロープの数と結び目の数が同じ | [D.py](ABC293/D.py) |
| [ABC293 E](ABC293/E.md) | Geometric Progression | 割る数を大きくして、等比数列の公式を使う | [E.py](ABC293/E.py) |
| [ABC293 Ex](ABC293/Ex.md) | Optimal Path Decomposition | 答えを決めて、下から一番浅い塗り方を選ぶ | [Ex.py](ABC293/Ex.py) |
| [ABC293 F](ABC293/F.md) | Zero or One | 桁数を決めると、候補は1つだけ | [F.py](ABC293/F.py) |
| [ABC293 G](ABC293/G.md) | Triple Index | 区間を少しずつ動かす順番を工夫する | [G.py](ABC293/G.py) |
| [ABC294 A](ABC294/A.md) | Filter | 偶数だけ残す | [A.py](ABC294/A.py) |
| [ABC294 B](ABC294/B.md) | ASCII Art | 数を文字に直す | [B.py](ABC294/B.py) |
| [ABC294 C](ABC294/C.md) | Merge Sequences | まとめて並べ替えて、番号を引く | [C.py](ABC294/C.py) |
| [ABC294 D](ABC294/D.md) | Bank | 一番小さい人の番号は、前にもどらない | [D.py](ABC294/D.py) |
| [ABC294 E](ABC294/E.md) | 2xN Grid | 2つの列の区切りを合わせて進む | [E.py](ABC294/E.py) |
| [ABC294 Ex](ABC294/Ex.md) | K-Coloring | 色ではなく「同じ色かどうか」だけを覚える | [Ex.py](ABC294/Ex.py) |
| [ABC294 F](ABC294/F.md) | Sugar Water 2 | 濃度を決めて、組を数える | [F.py](ABC294/F.py) |
| [ABC294 G](ABC294/G.md) | Distance Queries on a Tree | 辺の重みを、部分木全体に効かせる | [G.py](ABC294/G.py) |
| [ABC295 A](ABC295/A.md) | Probably English | 決まった単語があるか | [A.py](ABC295/A.py) |
| [ABC295 B](ABC295/B.md) | Bombs | 新しい盤面に結果を書く | [B.py](ABC295/B.py) |
| [ABC295 C](ABC295/C.md) | Socks | 色ごとに2で割る | [C.py](ABC295/C.py) |
| [ABC295 D](ABC295/D.md) | Three Days Ago | 偶奇の様子が同じ場所を2つ選ぶ | [D.py](ABC295/D.py) |
| [ABC295 E](ABC295/E.md) | Kth Number | 期待値を「v 以上になる確率」の合計に直す | [E.py](ABC295/E.py) |
| [ABC295 Ex](ABC295/Ex.md) | E or m | 列が今まで全部1かどうかを覚える | [Ex.py](ABC295/Ex.py) |
| [ABC295 F](ABC295/F.md) | substr = S | S が出てくる桁の位置を決める | [F.py](ABC295/F.py) |
| [ABC295 G](ABC295/G.md) | Minimum Reachable City | もどる矢印で、道をまとめる | [G.py](ABC295/G.py) |
| [ABC296 A](ABC296/A.md) | Alternately | となり同士が違うか | [A.py](ABC296/A.py) |
| [ABC296 B](ABC296/B.md) | Chessboard | 列は文字、行は下から | [B.py](ABC296/B.py) |
| [ABC296 C](ABC296/C.md) | Gap Existence | 引き算の相手を集合から探す | [C.py](ABC296/C.py) |
| [ABC296 D](ABC296/D.md) | M<=ab | 小さい方を √M まで試す | [D.py](ABC296/D.py) |
| [ABC296 E](ABC296/E.md) | Transition Game | 輪の中の数なら必ず勝てる | [E.py](ABC296/E.py) |
| [ABC296 Ex](ABC296/Ex.md) | Unite | 1行のつながり方を状態にする | [Ex.py](ABC296/Ex.py) |
| [ABC296 F](ABC296/F.md) | Simultaneous Swap | 入れかえの回数の偶奇は変えられない | [F.py](ABC296/F.py) |
| [ABC296 G](ABC296/G.md) | Polygon and Points | 下側と上側の折れ線に分ける | [G.py](ABC296/G.py) |
| [ABC297 A](ABC297/A.md) | Double Click | となりとの差を見る | [A.py](ABC297/A.py) |
| [ABC297 B](ABC297/B.md) | chess960 | 場所を調べて条件を確かめる | [B.py](ABC297/B.py) |
| [ABC297 C](ABC297/C.md) | PC on the Table | 左から順に置きかえる | [C.py](ABC297/C.py) |
| [ABC297 D](ABC297/D.md) | Count Subtractions | 引き算をまとめて割り算にする | [D.py](ABC297/D.py) |
| [ABC297 E](ABC297/E.md) | Kth Takoyaki Set | 小さい順に作っていく | [E.py](ABC297/E.py) |
| [ABC297 Ex](ABC297/Ex.md) | Diff Adjacent | 同じ数の続きを、符号で打ち消す | [Ex.py](ABC297/Ex.py) |
| [ABC297 F](ABC297/F.md) | Minimum Bounding Box 2 | 4つの辺に触れるように選ぶ | [F.py](ABC297/F.py) |
| [ABC297 G](ABC297/G.md) | Constrained Nim 2 | L 個ずつ区切ったグランディ数 | [G.py](ABC297/G.py) |
| [ABC298 A](ABC298/A.md) | Job Interview | あるかないかを調べる | [A.py](ABC298/A.py) |
| [ABC298 B](ABC298/B.md) | Coloring Matrix | 90 度ずつ回して調べる | [B.py](ABC298/B.py) |
| [ABC298 C](ABC298/C.md) | Cards Query Problem | 箱ごとと、数ごとの両方で記録する | [C.py](ABC298/C.py) |
| [ABC298 D](ABC298/D.md) | Writing a Numeral | 前と後ろの桁を変える | [D.py](ABC298/D.py) |
| [ABC298 E](ABC298/E.md) | Unfair Sugoroku | 2人の場所と、どちらの番か | [E.py](ABC298/E.py) |
| [ABC298 Ex](ABC298/Ex.md) | Sum of Min of Length | 道の真ん中で木を2つに切る | [Ex.py](ABC298/Ex.py) |
| [ABC298 F](ABC298/F.md) | Rook Score | 交わるマスに数があるときだけ引く | [F.py](ABC298/F.py) |
| [ABC298 G](ABC298/G.md) | Strawberry War | 最小値を決めて、最大値を小さくする | [G.py](ABC298/G.py) |
| [ABC299 A](ABC299/A.md) | Treasure Chest | 間にあるか | [A.py](ABC299/A.py) |
| [ABC299 B](ABC299/B.md) | Trick Taking | 対象の色を先に決める | [B.py](ABC299/B.py) |
| [ABC299 C](ABC299/C.md) | Dango | o が続く長さの最大 | [C.py](ABC299/C.py) |
| [ABC299 D](ABC299/D.md) | Find by Query | 0 と 1 にはさまれた区間を半分にする | [D.py](ABC299/D.py) |
| [ABC299 E](ABC299/E.md) | Nearest Black Vertex | 黒にできない頂点を先に消す | [E.py](ABC299/E.py) |
| [ABC299 Ex](ABC299/Ex.md) | Dice Sum Infinity | 目標を少し通りすぎた状態を、未知数にする | [Ex.py](ABC299/Ex.py) |
| [ABC299 F](ABC299/F.md) | Square Subsequence | 1回目の終わりの場所を決める | [F.py](ABC299/F.py) |
| [ABC299 G](ABC299/G.md) | Minimum Permutation | 後で出てくるなら、大きい数を捨てる | [G.py](ABC299/G.py) |
| [ABC300 A](ABC300/A.md) | N-choice question | 答えの番号を探す | [A.py](ABC300/A.py) |
| [ABC300 B](ABC300/B.md) | Same Map in the RPG World | ずらし方を全部試す | [B.py](ABC300/B.py) |
| [ABC300 C](ABC300/C.md) | Cross | 中心から4つの斜めに伸ばす | [C.py](ABC300/C.py) |
| [ABC300 D](ABC300/D.md) | AABCC | 小さい2つを決めて、最後の素数を数える | [D.py](ABC300/D.py) |
| [ABC300 E](ABC300/E.md) | Dice Product 3 | 2, 3, 5 の個数を状態にする | [E.py](ABC300/E.py) |
| [ABC300 Ex](ABC300/Ex.md) | Fibonacci: Revisited | 偶数番目と奇数番目に分けながら、半分にしていく | [Ex.py](ABC300/Ex.py) |
| [ABC300 F](ABC300/F.md) | More Holidays | 始まりは最初の1回分だけでよい | [F.py](ABC300/F.py) |
| [ABC300 G](ABC300/G.md) | P-smooth number | 素数を2つの組に分ける | [G.py](ABC300/G.py) |

## ABC301～310

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC301 A](ABC301/A.md) | Overall Winner | 同じ勝ち数なら先に届いた方 | [A.py](ABC301/A.py) |
| [ABC301 B](ABC301/B.md) | Fill the Gaps | 間を1ずつうめる | [B.py](ABC301/B.py) |
| [ABC301 C](ABC301/C.md) | AtCoder Cards | 足りない文字を @ でうめる | [C.py](ABC301/C.py) |
| [ABC301 D](ABC301/D.md) | Bitmask | 上の桁から、1 にできるか試す | [D.py](ABC301/D.py) |
| [ABC301 E](ABC301/E.md) | Pac-Takahashi | お菓子の間の距離を求めて、ビット DP | [E.py](ABC301/E.py) |
| [ABC301 Ex](ABC301/Ex.md) | Difference of Distance | 同じ重さの辺だけで、橋になっているか | [Ex.py](ABC301/Ex.py) |
| [ABC301 F](ABC301/F.md) | Anti-DDoS | 初めて同じ大文字が出るまでを、まとめて数える | [F.py](ABC301/F.py) |
| [ABC301 G](ABC301/G.md) | Worst Picture | 2本の直線の交点から撮る | [G.py](ABC301/G.py) |
| [ABC302 A](ABC302/A.md) | Attack | 整数の切り上げ | [A.py](ABC302/A.py) |
| [ABC302 B](ABC302/B.md) | Find snuke | 8方向を全部試す | [B.py](ABC302/B.py) |
| [ABC302 C](ABC302/C.md) | Almost Equal | 並べ方を全部試す | [C.py](ABC302/C.py) |
| [ABC302 D](ABC302/D.md) | Impartial Gift | 大きい方から見て、大きい方を捨てる | [D.py](ABC302/D.py) |
| [ABC302 E](ABC302/E.md) | Isolation | 隣の集合と、1人ぼっちの数を持つ | [E.py](ABC302/E.py) |
| [ABC302 Ex](ABC302/Ex.md) | Ball Collector | もどせる UnionFind を木の上で使う | [Ex.py](ABC302/Ex.py) |
| [ABC302 F](ABC302/F.md) | Merge Set | 数と集合を交互に進む | [F.py](ABC302/F.py) |
| [ABC302 G](ABC302/G.md) | Sort from 1 to 4 | 短い輪から先に直す | [G.py](ABC302/G.py) |
| [ABC303 A](ABC303/A.md) | Similar String | 似た文字を1つにそろえる | [A.py](ABC303/A.py) |
| [ABC303 B](ABC303/B.md) | Discord | となりになった組を集める | [B.py](ABC303/B.py) |
| [ABC303 C](ABC303/C.md) | Dash | 1歩ずつそのまま動かす | [C.py](ABC303/C.py) |
| [ABC303 D](ABC303/D.md) | Shift vs. CapsLock | ランプが ON か OFF かの2つの状態 | [D.py](ABC303/D.py) |
| [ABC303 E](ABC303/E.md) | A Gift From the Stars | 葉から数えて、3つごとに中心がある | [E.py](ABC303/E.py) |
| [ABC303 Ex](ABC303/Ex.md) | Constrained Tree Degree | 次数の列から、木の個数が分かる | [Ex.py](ABC303/Ex.py) |
| [ABC303 F](ABC303/F.md) | Damage over Time | 残りのターン数で、最善の呪文が決まる | [F.py](ABC303/F.py) |
| [ABC303 G](ABC303/G.md) | Bags Game | 残りの長さをそろえて、最小値をまとめて求める | [G.py](ABC303/G.py) |
| [ABC304 A](ABC304/A.md) | First Player | 始まりを変えて1周する | [A.py](ABC304/A.py) |
| [ABC304 B](ABC304/B.md) | Subscribers | 上から3桁を残す | [B.py](ABC304/B.py) |
| [ABC304 C](ABC304/C.md) | Virus | 近い人へ順に広げる | [C.py](ABC304/C.py) |
| [ABC304 D](ABC304/D.md) | A Piece of Cake | イチゴのあるピースだけを数える | [D.py](ABC304/D.py) |
| [ABC304 E](ABC304/E.md) | Good Graph | つながってはいけない組を、集合で覚える | [E.py](ABC304/E.py) |
| [ABC304 Ex](ABC304/Ex.md) | Constrained Topological Sort | 矢印に合わせて、締め切りを縮めておく | [Ex.py](ABC304/Ex.py) |
| [ABC304 F](ABC304/F.md) | Shift Table | 一番短い周期で数える | [F.py](ABC304/F.py) |
| [ABC304 G](ABC304/G.md) | Max of Medians | 上の桁から決めて、組を最大何個作れるか調べる | [G.py](ABC304/G.py) |
| [ABC305 A](ABC305/A.md) | Water Station | 5 の倍数に四捨五入 | [A.py](ABC305/A.py) |
| [ABC305 B](ABC305/B.md) | ABCDEFG | 場所の数に直す | [B.py](ABC305/B.py) |
| [ABC305 C](ABC305/C.md) | Snuke the Cookie Picker | 長方形の中の「.」を探す | [C.py](ABC305/C.py) |
| [ABC305 D](ABC305/D.md) | Sleep Log | 時刻0からの睡眠時間を求めておく | [D.py](ABC305/D.py) |
| [ABC305 E](ABC305/E.md) | Art Gallery on Graph | 残りの体力が多い順に広げる | [E.py](ABC305/E.py) |
| [ABC305 Ex](ABC305/Ex.md) | Shojin | 1日の長さは27以下、日数には罰金を付ける | [Ex.py](ABC305/Ex.py) |
| [ABC305 F](ABC305/F.md) | Dungeon Explore | 深さ優先で進んで、行き止まりならもどる | [F.py](ABC305/F.py) |
| [ABC305 G](ABC305/G.md) | Banned Substrings | 最後の5文字を状態にして、行列を累乗する | [G.py](ABC305/G.py) |
| [ABC306 A](ABC306/A.md) | Echo | 2文字ずつに増やす | [A.py](ABC306/A.py) |
| [ABC306 B](ABC306/B.md) | Base 2 | 2 の累乗を掛けて足す | [B.py](ABC306/B.py) |
| [ABC306 C](ABC306/C.md) | Centers | 2回目に出てきた順に並べる | [C.py](ABC306/C.py) |
| [ABC306 D](ABC306/D.md) | Poisonous Full-Course | お腹の状態を2つに分ける | [D.py](ABC306/D.py) |
| [ABC306 E](ABC306/E.md) | Best Performances | 上位 K 個と、残りの2つの組に分ける | [E.py](ABC306/E.py) |
| [ABC306 Ex](ABC306/Ex.md) | Balance Scale | 一番軽いグループを取り除いていく | [Ex.py](ABC306/Ex.py) |
| [ABC306 F](ABC306/F.md) | Merge Sets | 自分の中の順位と、相手の中の順位に分ける | [F.py](ABC306/F.py) |
| [ABC306 G](ABC306/G.md) | Return to 1 | 輪の長さの最大公約数を調べる | [G.py](ABC306/G.py) |
| [ABC307 A](ABC307/A.md) | Weekly Records | 7日ずつ足す | [A.py](ABC307/A.py) |
| [ABC307 B](ABC307/B.md) | racecar | つなげ方を全部試す | [B.py](ABC307/B.py) |
| [ABC307 C](ABC307/C.md) | Ideal Sheet | 2枚のシートをずらして全部試す | [C.py](ABC307/C.py) |
| [ABC307 D](ABC307/D.md) | Mismatched Parentheses | スタックで、開きかっこの場所を覚える | [D.py](ABC307/D.py) |
| [ABC307 E](ABC307/E.md) | Distinct Adjacent | 1周して、最初の人と同じかどうか | [E.py](ABC307/E.py) |
| [ABC307 Ex](ABC307/Ex.md) | Marquee | 「違いの2乗」の合計を FFT で求める | [Ex.py](ABC307/Ex.py) |
| [ABC307 F](ABC307/F.md) | Virus 2 | 1日ごとに、その日の距離で広げる | [F.py](ABC307/F.py) |
| [ABC307 G](ABC307/G.md) | Approximate Equalization | 大きい方の値を何個使ったか | [G.py](ABC307/G.py) |
| [ABC308 A](ABC308/A.md) | New Scheme | 3つの条件を全部調べる | [A.py](ABC308/A.py) |
| [ABC308 B](ABC308/B.md) | Default Price | 辞書にない場合の値 | [B.py](ABC308/B.py) |
| [ABC308 C](ABC308/C.md) | Standings | 分数の大小を整数でくらべる | [C.py](ABC308/C.py) |
| [ABC308 D](ABC308/D.md) | Snuke Maze | 次の文字のマスにだけ進む | [D.py](ABC308/D.py) |
| [ABC308 E](ABC308/E.md) | MEX | 真ん中の E を決めて数える | [E.py](ABC308/E.py) |
| [ABC308 Ex](ABC308/Ex.md) | Make Q | 頂点を1つ除いた最短距離を、分割して求める | [Ex.py](ABC308/Ex.py) |
| [ABC308 F](ABC308/F.md) | Vouchers | 安い商品から順に、使えるクーポンの中で一番お得なものを使う | [F.py](ABC308/F.py) |
| [ABC308 G](ABC308/G.md) | Minimum Xor Pair Query | XOR の最小は、並べたときの隣同士 | [G.py](ABC308/G.py) |
| [ABC309 A](ABC309/A.md) | Nine | 行が同じか確かめる | [A.py](ABC309/A.py) |
| [ABC309 B](ABC309/B.md) | Rotate | 外側を1周する順に並べる | [B.py](ABC309/B.py) |
| [ABC309 C](ABC309/C.md) | Medicine | 薬が減る日だけを調べる | [C.py](ABC309/C.py) |
| [ABC309 D](ABC309/D.md) | Add One Edge | それぞれの側で一番遠い頂点をつなぐ | [D.py](ABC309/D.py) |
| [ABC309 E](ABC309/E.md) | Family and Insurance | 保険の残りの代数を、子に伝える | [E.py](ABC309/E.py) |
| [ABC309 Ex](ABC309/Ex.md) | Simple Path Counting Problem | 壁を鏡に見立てて、輪の上の計算にする | [Ex.py](ABC309/Ex.py) |
| [ABC309 F](ABC309/F.md) | Box in Box | 3辺を並べ替えて、1つずつ条件を減らす | [F.py](ABC309/F.py) |
| [ABC309 G](ABC309/G.md) | Ban Permutation | だめな場所に置いたものを、足し引きして数える | [G.py](ABC309/G.py) |
| [ABC310 A](ABC310/A.md) | Order Something Else | 安い方を選ぶ | [A.py](ABC310/A.py) |
| [ABC310 B](ABC310/B.md) | Strictly Superior | 条件をそのまま調べる | [B.py](ABC310/B.py) |
| [ABC310 C](ABC310/C.md) | Reversible | 逆さまと小さい方にそろえる | [C.py](ABC310/C.py) |
| [ABC310 D](ABC310/D.md) | Peaceful Teams | 1人ずつ、入るチームを決める | [D.py](ABC310/D.py) |
| [ABC310 E](ABC310/E.md) | NAND repeatedly | 終わりの場所を決めて、0 と 1 の個数を持つ | [E.py](ABC310/E.py) |
| [ABC310 Ex](ABC310/Ex.md) | Negative Cost | 魔力の合計が 0 以下なら、順番は並べ替えられる | [Ex.py](ABC310/Ex.py) |
| [ABC310 F](ABC310/F.md) | Make 10 Again | 作れる和の集合を状態にする | [F.py](ABC310/F.py) |
| [ABC310 G](ABC310/G.md) | Takahashi And Pass-The-Ball Game | 移動の回数を2倍ずつ増やす | [G.py](ABC310/G.py) |

## ABC311～320

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC311 A](ABC311/A.md) | First ABC | 3つの場所の最大 | [A.py](ABC311/A.py) |
| [ABC311 B](ABC311/B.md) | Vacation Together | 全員が暇な日の続き | [B.py](ABC311/B.py) |
| [ABC311 C](ABC311/C.md) | Find it! | N 回進めば、必ず輪の中にいる | [C.py](ABC311/C.py) |
| [ABC311 D](ABC311/D.md) | Grid Ice Floor | 止まれるマスを頂点と見る | [D.py](ABC311/D.py) |
| [ABC311 E](ABC311/E.md) | Defect-free Squares | 右下の角ごとに、一番大きい正方形を求める | [E.py](ABC311/E.py) |
| [ABC311 Ex](ABC311/Ex.md) | Many Illumination Plans | 重い子から先に計算して、使い回す | [Ex.py](ABC311/Ex.py) |
| [ABC311 F](ABC311/F.md) | Yet Another Grid Task | 列ごとの高さに直す | [F.py](ABC311/F.py) |
| [ABC311 G](ABC311/G.md) | One More Grid Task | 行の範囲を決めて、列ごとの最小をまとめる | [G.py](ABC311/G.py) |
| [ABC312 A](ABC312/A.md) | Chord | 決まった文字列か | [A.py](ABC312/A.py) |
| [ABC312 B](ABC312/B.md) | TaK Code | 形を重ねてくらべる | [B.py](ABC312/B.py) |
| [ABC312 C](ABC312/C.md) | Invisible Hand | 変わる値段だけを試す | [C.py](ABC312/C.py) |
| [ABC312 D](ABC312/D.md) | Count Bracket Sequences | 開いているかっこの数を状態にする | [D.py](ABC312/D.py) |
| [ABC312 E](ABC312/E.md) | Tangency of Cuboids | 小さいマスに番号を書いて、隣をくらべる | [E.py](ABC312/E.py) |
| [ABC312 Ex](ABC312/Ex.md) | snukesnuke | もとになる短い文字列ごとに、使った回数を覚える | [Ex.py](ABC312/Ex.py) |
| [ABC312 F](ABC312/F.md) | Cans and Openers | 缶切りは、なくなったときだけ取る | [F.py](ABC312/F.py) |
| [ABC312 G](ABC312/G.md) | Avoid Straight Line | 一直線に並ぶ3つを引く | [G.py](ABC312/G.py) |
| [ABC313 A](ABC313/A.md) | To Be Saikyo | ほかの人の最大をこえる | [A.py](ABC313/A.py) |
| [ABC313 B](ABC313/B.md) | Who is Saikyo? | 負けたことのない人 | [B.py](ABC313/B.py) |
| [ABC313 C](ABC313/C.md) | Approximate Equalization 2 | 目標の列との差を足す | [C.py](ABC313/C.py) |
| [ABC313 D](ABC313/D.md) | Odd or Even | 1つずつ抜いて聞く | [D.py](ABC313/D.py) |
| [ABC313 E](ABC313/E.md) | Duplicate | 後ろの文字から、消える時刻を求める | [E.py](ABC313/E.py) |
| [ABC313 Ex](ABC313/Ex.md) | Group Photo | 小さい順に置くと、隣の最小値の個数が決まる | [Ex.py](ABC313/Ex.py) |
| [ABC313 F](ABC313/F.md) | Flip Machines | 触れたいカードと、触れたくないカードに分ける | [F.py](ABC313/F.py) |
| [ABC313 G](ABC313/G.md) | Redistribution of Piles | 形は、減らした回数で決まる | [G.py](ABC313/G.py) |
| [ABC314 A](ABC314/A.md) | 3.14 | 文字列で途中まで | [A.py](ABC314/A.py) |
| [ABC314 B](ABC314/B.md) | Roulette | 少ない賭け方の人を選ぶ | [B.py](ABC314/B.py) |
| [ABC314 C](ABC314/C.md) | Rotate Colored Subsequence | 色ごとに場所を集めて、1つずらす | [C.py](ABC314/C.py) |
| [ABC314 D](ABC314/D.md) | LOWER | 全体の変更は、最後の1回だけが効く | [D.py](ABC314/D.py) |
| [ABC314 E](ABC314/E.md) | Roulettes | 0 が出たらやり直し、を式で消す | [E.py](ABC314/E.py) |
| [ABC314 Ex](ABC314/Ex.md) | Disk and Segments | 一番遠い線分までの距離は、すり鉢の形 | [Ex.py](ABC314/Ex.py) |
| [ABC314 F](ABC314/F.md) | A Certain Game | チームの合体を木にして、上から足す | [F.py](ABC314/F.py) |
| [ABC314 G](ABC314/G.md) | Amulets | 何匹目まで進むのに、お守りがいくつ必要か | [G.py](ABC314/G.py) |
| [ABC315 A](ABC315/A.md) | tcdr | 母音を取り除く | [A.py](ABC315/A.py) |
| [ABC315 B](ABC315/B.md) | The Middle Day | 真ん中の日を月ごとに引く | [B.py](ABC315/B.py) |
| [ABC315 C](ABC315/C.md) | Flavors | 違う味と同じ味に分けて考える | [C.py](ABC315/C.py) |
| [ABC315 D](ABC315/D.md) | Magical Cookies | 行と列ごとに、色の個数だけを数える | [D.py](ABC315/D.py) |
| [ABC315 E](ABC315/E.md) | Prerequisites | 必要な本をたどって、下から並べる | [E.py](ABC315/E.py) |
| [ABC315 Ex](ABC315/Ex.md) | Typical Convolution Problem | 前半から後半への影響を、まとめて計算する | [Ex.py](ABC315/Ex.py) |
| [ABC315 F](ABC315/F.md) | Shortcuts | 飛ばすのは30個まで | [F.py](ABC315/F.py) |
| [ABC315 G](ABC315/G.md) | Ai + Bj + Ck = X (1 <= i, j, k <= N) | k を決めて、1次の不定方程式を解く | [G.py](ABC315/G.py) |
| [ABC317 A](ABC317/A.md) | Potions | 足りる最初の薬 | [A.py](ABC317/A.py) |
| [ABC317 B](ABC317/B.md) | MissingNo. | 間がぬけた場所 | [B.py](ABC317/B.py) |
| [ABC317 C](ABC317/C.md) | Remembering the Days | 道を全部試す | [C.py](ABC317/C.py) |
| [ABC317 D](ABC317/D.md) | President | 議席の数でナップサック | [D.py](ABC317/D.py) |
| [ABC317 E](ABC317/E.md) | Avoid Eye Contact | 見られているマスに先に印を付ける | [E.py](ABC317/E.py) |
| [ABC317 Ex](ABC317/Ex.md) | Walk | 分数の形の式を、行列の積で求める | [Ex.py](ABC317/Ex.py) |
| [ABC317 F](ABC317/F.md) | Nim | 上の桁から決めて、余りを覚える | [F.py](ABC317/F.py) |
| [ABC317 G](ABC317/G.md) | Rearranging | 完全マッチングを M 回取り出す | [G.py](ABC317/G.py) |
| [ABC318 A](ABC318/A.md) | Full Moon | 同じ間かくの日を数える | [A.py](ABC318/A.py) |
| [ABC318 B](ABC318/B.md) | Overlapping sheets | マスに印をつける | [B.py](ABC318/B.py) |
| [ABC318 C](ABC318/C.md) | Blue Spring | 高い日から順に、まとめて置きかえる | [C.py](ABC318/C.py) |
| [ABC318 D](ABC318/D.md) | General Weighted Max Matching | 小さい番号の頂点の相手を決めていく | [D.py](ABC318/D.py) |
| [ABC318 E](ABC318/E.md) | Sandwiches | 同じ値の2つの間にある、違う値を数える | [E.py](ABC318/E.py) |
| [ABC318 Ex](ABC318/Ex.md) | Count Strong Test Cases | 間違いの条件を、輪ごとの確率に直す | [Ex.py](ABC318/Ex.py) |
| [ABC318 F](ABC318/F.md) | Octopus | 条件が変わる場所だけを調べる | [F.py](ABC318/F.py) |
| [ABC318 G](ABC318/G.md) | Typical Path Problem | B から見て、A と C の共通の関所があるか | [G.py](ABC318/G.py) |
| [ABC319 A](ABC319/A.md) | Legendary Players | 名前からレートへの表 | [A.py](ABC319/A.py) |
| [ABC319 B](ABC319/B.md) | Measure | 約数を小さい順に試す | [B.py](ABC319/B.py) |
| [ABC319 C](ABC319/C.md) | False Hope | マスを見る順番を全部試す | [C.py](ABC319/C.py) |
| [ABC319 D](ABC319/D.md) | Minimum Width | 横幅を決めれば、行数が分かる | [D.py](ABC319/D.py) |
| [ABC319 E](ABC319/E.md) | Bus Stops | 840 で割った余りごとに計算しておく | [E.py](ABC319/E.py) |
| [ABC319 F](ABC319/F.md) | Fighter Takahashi | 飲んだ薬の集合ごとに、一番強い状態を持つ | [F.py](ABC319/F.py) |
| [ABC319 G](ABC319/G.md) | Counting Shortest Paths | 引き算で、消されていない辺を数える | [G.py](ABC319/G.py) |
| [ABC320 A](ABC320/A.md) | Leyland Number | 式の通りに計算する | [A.py](ABC320/A.py) |
| [ABC320 B](ABC320/B.md) | Longest Palindrome | 部分文字列を全部調べる | [B.py](ABC320/B.py) |
| [ABC320 C](ABC320/C.md) | Slot Strategy 2 (Easy) | 止める順番と数字を全部試す | [C.py](ABC320/C.py) |
| [ABC320 D](ABC320/D.md) | Relative Position | 分かった人から、位置を広げる | [D.py](ABC320/D.py) |
| [ABC320 E](ABC320/E.md) | Somen Nagashi | 列にいる人と、もどってくる人の2つのヒープ | [E.py](ABC320/E.py) |
| [ABC320 F](ABC320/F.md) | Fuel Round Trip | 行きと帰りの燃料を、同時に持つ | [F.py](ABC320/F.py) |
| [ABC320 G](ABC320/G.md) | Slot Strategy 2 (Hard) | 早い時刻から順に、マッチングを広げる | [G.py](ABC320/G.py) |

## ABC321～330

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC321 A](ABC321/A.md) | 321-like Checker | となりの桁が減っているか | [A.py](ABC321/A.py) |
| [ABC321 B](ABC321/B.md) | Cutoff | 0〜100 点を全部試す | [B.py](ABC321/B.py) |
| [ABC321 C](ABC321/C.md) | 321-like Searcher | 数字の集合を選べば、数が1つ決まる | [C.py](ABC321/C.py) |
| [ABC321 D](ABC321/D.md) | Set Menu | 合計が P 以下の相手だけ、そのまま足す | [D.py](ABC321/D.py) |
| [ABC321 E](ABC321/E.md) | Complete Binary Tree | 上に登ってから、もう一方の子へ下りる | [E.py](ABC321/E.py) |
| [ABC321 F](ABC321/F.md) | #(subset sum = K) with Add and Erase | 加えたボールの計算を、逆にたどって取り消す | [F.py](ABC321/F.py) |
| [ABC321 G](ABC321/G.md) | Electric Circuit | 連結成分ごとに、できる確率を足す | [G.py](ABC321/G.py) |
| [ABC322 A](ABC322/A.md) | First ABC 2 | 最初に出てくる場所 | [A.py](ABC322/A.py) |
| [ABC322 B](ABC322/B.md) | Prefix and Suffix | 先頭と後ろの判定 | [B.py](ABC322/B.py) |
| [ABC322 C](ABC322/C.md) | Festival | 後ろから、花火の日を覚えて進む | [C.py](ABC322/C.py) |
| [ABC322 D](ABC322/D.md) | Polyomino | 置き方を全部、16ビットで表す | [D.py](ABC322/D.py) |
| [ABC322 E](ABC322/E.md) | Product Development | パラメーターの値の組を状態にする | [E.py](ABC322/E.py) |
| [ABC322 F](ABC322/F.md) | Vacation Query | 0 と 1 の情報を両方持って、入れかえる | [F.py](ABC322/F.py) |
| [ABC322 G](ABC322/G.md) | Two Kinds of Base | 大きい桁から決めると、答えは1つだけ | [G.py](ABC322/G.py) |
| [ABC323 A](ABC323/A.md) | Weak Beats | 偶数番目だけを見る | [A.py](ABC323/A.py) |
| [ABC323 B](ABC323/B.md) | Round-Robin Tournament | 勝ち数で並べる | [B.py](ABC323/B.py) |
| [ABC323 C](ABC323/C.md) | World Tour Finals | 点数の高い問題から解く | [C.py](ABC323/C.py) |
| [ABC323 D](ABC323/D.md) | Merge Slimes | 合体は、2進数のくり上がり | [D.py](ABC323/D.py) |
| [ABC323 E](ABC323/E.md) | Playlist | 曲が始まる時刻の確率を求める | [E.py](ABC323/E.py) |
| [ABC323 F](ABC323/F.md) | Push and Carry | 縦と横の、どちらを先に押すか | [F.py](ABC323/F.py) |
| [ABC323 G](ABC323/G.md) | Inversion of Tree | 行列木定理と、固有多項式 | [G.py](ABC323/G.py) |
| [ABC324 A](ABC324/A.md) | Same | 全部同じか | [A.py](ABC324/A.py) |
| [ABC324 B](ABC324/B.md) | 3-smooth Numbers | 割れるだけ割る | [B.py](ABC324/B.py) |
| [ABC324 C](ABC324/C.md) | Error Correction | 前から同じ長さと、後ろから同じ長さ | [C.py](ABC324/C.py) |
| [ABC324 D](ABC324/D.md) | Square Permutation | 平方数の方を全部調べる | [D.py](ABC324/D.py) |
| [ABC324 E](ABC324/E.md) | Joint Two Strings | 前から合う長さと、後ろから合う長さ | [E.py](ABC324/E.py) |
| [ABC324 F](ABC324/F.md) | Beautiful Path | 今の比より良い道があるかを、繰り返し調べる | [F.py](ABC324/F.py) |
| [ABC324 G](ABC324/G.md) | Generate Arrays | 小さい方だけを動かす | [G.py](ABC324/G.py) |
| [ABC325 A](ABC325/A.md) | Takahashi san | 名字に san をつける | [A.py](ABC325/A.py) |
| [ABC325 B](ABC325/B.md) | World Meeting | 24 通りの時刻を試す | [B.py](ABC325/B.py) |
| [ABC325 C](ABC325/C.md) | Sensors | つながったセンサーをまとめて消していく | [C.py](ABC325/C.py) |
| [ABC325 D](ABC325/D.md) | Printing Machine | 早く出てしまう商品から印字する | [D.py](ABC325/D.py) |
| [ABC325 E](ABC325/E.md) | Our clients, please wait a moment | 車の最短と、電車の最短を足す | [E.py](ABC325/E.py) |
| [ABC325 F](ABC325/F.md) | Sensor Optimization Dilemma | センサー1の個数ごとに、センサー2の最小の個数を持つ | [F.py](ABC325/F.py) |
| [ABC325 G](ABC325/G.md) | offence | 区間ごとに、最小の長さを求める | [G.py](ABC325/G.py) |
| [ABC326 A](ABC326/A.md) | 2UP3DOWN | 差で場合を分ける | [A.py](ABC326/A.py) |
| [ABC326 B](ABC326/B.md) | 326-like Numbers | N から順に探す | [B.py](ABC326/B.py) |
| [ABC326 C](ABC326/C.md) | Peak | 左端をプレゼントに合わせる | [C.py](ABC326/C.py) |
| [ABC326 D](ABC326/D.md) | ABC Puzzle | 1行ずつ、置き方を試す | [D.py](ABC326/D.py) |
| [ABC326 E](ABC326/E.md) | Revenge of "The Salary of AtCoder Inc." | その目に着く確率を求める | [E.py](ABC326/E.py) |
| [ABC326 F](ABC326/F.md) | Robot Rotation | 縦と横に分けて、それぞれ半分全列挙 | [F.py](ABC326/F.py) |
| [ABC326 G](ABC326/G.md) | Unlock Achievement | 「あきらめる報酬」と「払うコスト」の最小カット | [G.py](ABC326/G.py) |
| [ABC327 A](ABC327/A.md) | ab | ab か ba を探す | [A.py](ABC327/A.py) |
| [ABC327 B](ABC327/B.md) | A^A | A は小さい範囲だけ | [B.py](ABC327/B.py) |
| [ABC327 C](ABC327/C.md) | Number Place | 行・列・3×3 を集合で調べる | [C.py](ABC327/C.py) |
| [ABC327 D](ABC327/D.md) | Good Tuple Problem | 2色で塗り分けられるか | [D.py](ABC327/D.py) |
| [ABC327 E](ABC327/E.md) | Maximize Rating | 選んだ個数ごとに、分子を最大にする | [E.py](ABC327/E.py) |
| [ABC327 F](ABC327/F.md) | Apples | りんごを、カゴの左端の範囲に置きかえる | [F.py](ABC327/F.py) |
| [ABC327 G](ABC327/G.md) | Many Good Tuple Problems | 二部グラフを、辺の数ごとに数える | [G.py](ABC327/G.py) |
| [ABC328 A](ABC328/A.md) | Not Too Hard | X 以下だけ足す | [A.py](ABC328/A.py) |
| [ABC328 B](ABC328/B.md) | 11/11 | 月と日の文字の種類 | [B.py](ABC328/B.py) |
| [ABC328 C](ABC328/C.md) | Consecutive | 隣と同じ場所の累積和 | [C.py](ABC328/C.py) |
| [ABC328 D](ABC328/D.md) | Take ABC | 積みながら、最後の3文字を見る | [D.py](ABC328/D.py) |
| [ABC328 E](ABC328/E.md) | Modulo MST | 全域木を全部試す | [E.py](ABC328/E.py) |
| [ABC328 F](ABC328/F.md) | Good Set Query | 差の情報を持つ UnionFind | [F.py](ABC328/F.py) |
| [ABC328 G](ABC328/G.md) | Cut and Reorder | A のどの部分を使ったかを、ビットで持つ | [G.py](ABC328/G.py) |
| [ABC329 A](ABC329/A.md) | Spread | 空白で区切る | [A.py](ABC329/A.py) |
| [ABC329 B](ABC329/B.md) | Next | 最大を除いた最大 | [B.py](ABC329/B.py) |
| [ABC329 C](ABC329/C.md) | Count xxx | 文字ごとに、一番長い続きを調べる | [C.py](ABC329/C.py) |
| [ABC329 D](ABC329/D.md) | Election Quick Report | 今の当選者と、1票増えた人だけをくらべる | [D.py](ABC329/D.py) |
| [ABC329 E](ABC329/E.md) | Stamp | 最後に押したスタンプから、はがしていく | [E.py](ABC329/E.py) |
| [ABC329 F](ABC329/F.md) | Colored Ball | 少ない方を多い方に移して、箱を入れかえる | [F.py](ABC329/F.py) |
| [ABC329 G](ABC329/G.md) | Delivery on Tree | カゴの空きを番号にした木 DP | [G.py](ABC329/G.py) |
| [ABC330 A](ABC330/A.md) | Counting Passes | L 点以上を数える | [A.py](ABC330/A.py) |
| [ABC330 B](ABC330/B.md) | Minimize Abs 1 | 範囲の中におさめる | [B.py](ABC330/B.py) |
| [ABC330 C](ABC330/C.md) | Minimize Abs 2 | x を決めれば、y はほぼ決まる | [C.py](ABC330/C.py) |
| [ABC330 D](ABC330/D.md) | Counting Ls | 角のマスを決めて、行と列の個数を掛ける | [D.py](ABC330/D.py) |
| [ABC330 E](ABC330/E.md) | Mex and Update | 使われていない数を、ヒープに入れておく | [E.py](ABC330/E.py) |
| [ABC330 F](ABC330/F.md) | Minimize Bounding  Square | 縦と横は別々。外側から2つずつ組にする | [F.py](ABC330/F.py) |
| [ABC330 G](ABC330/G.md) | Inversion Squared | 転倒数を3つに分けて、期待値で計算する | [G.py](ABC330/G.py) |

## ABC331～340

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC331 A](ABC331/A.md) | Tomorrow | 繰り上がり | [A.py](ABC331/A.py) |
| [ABC331 B](ABC331/B.md) | Buy One Carton of Milk | パックの数を全部試す | [B.py](ABC331/B.py) |
| [ABC331 C](ABC331/C.md) | Sum of Numbers Greater Than Me | 値ごとの合計を、大きい方から足す | [C.py](ABC331/C.py) |
| [ABC331 D](ABC331/D.md) | Tile Pattern | 繰り返しの模様の累積和 | [D.py](ABC331/D.py) |
| [ABC331 E](ABC331/E.md) | Set Meal | 主菜ごとに、高い副菜から順に見る | [E.py](ABC331/E.py) |
| [ABC331 F](ABC331/F.md) | Palindrome Query | 前向きと後ろ向きのハッシュをくらべる | [F.py](ABC331/F.py) |
| [ABC331 G](ABC331/G.md) | Collect Them All | 「全部そろう」を「どれか出る」に直す | [G.py](ABC331/G.py) |
| [ABC332 A](ABC332/A.md) | Online Shopping | 送料の条件 | [A.py](ABC332/A.py) |
| [ABC332 B](ABC332/B.md) | Glass and Mug | 書かれた通りに K 回行う | [B.py](ABC332/B.py) |
| [ABC332 C](ABC332/C.md) | T-shirts | 洗濯の日ごとに、足りる枚数を数える | [C.py](ABC332/C.py) |
| [ABC332 D](ABC332/D.md) | Swapping Puzzle | 行と列の並べ方を全部試す | [D.py](ABC332/D.py) |
| [ABC332 E](ABC332/E.md) | Lucky bag | 袋を1つずつ、部分集合で埋める | [E.py](ABC332/E.py) |
| [ABC332 F](ABC332/F.md) | Random Update Query | 「掛けて足す」を区間に行う | [F.py](ABC332/F.py) |
| [ABC332 G](ABC332/G.md) | Not Too Many Balls | 最小カットは、番号の合計だけで決まる | [G.py](ABC332/G.py) |
| [ABC333 A](ABC333/A.md) | Three Threes | 文字のくり返し | [A.py](ABC333/A.py) |
| [ABC333 B](ABC333/B.md) | Pentagon | 辺か対角線か | [B.py](ABC333/B.py) |
| [ABC333 C](ABC333/C.md) | Repunit Trio | 1だけの数を3つ足したものを全部作る | [C.py](ABC333/C.py) |
| [ABC333 D](ABC333/D.md) | Erase Leaves | 一番大きい部分木だけを残す | [D.py](ABC333/D.py) |
| [ABC333 E](ABC333/E.md) | Takahashi Quest | 後ろから見て、必要なポーションだけ拾う | [E.py](ABC333/E.py) |
| [ABC333 F](ABC333/F.md) | Bomb Game 2 | 1周分の式を、代入して解く | [F.py](ABC333/F.py) |
| [ABC333 G](ABC333/G.md) | Nearest Fraction | 両側から分数ではさんでいく | [G.py](ABC333/G.py) |
| [ABC334 A](ABC334/A.md) | Christmas Present | 大きい方の名前 | [A.py](ABC334/A.py) |
| [ABC334 B](ABC334/B.md) | Christmas Trees | 割り算の切り捨てで数える | [B.py](ABC334/B.py) |
| [ABC334 C](ABC334/C.md) | Socks 2 | 残った1枚ずつを、隣同士で組にする | [C.py](ABC334/C.py) |
| [ABC334 D](ABC334/D.md) | Reindeer and Sleigh | 必要な数の少ないソリから引く | [D.py](ABC334/D.py) |
| [ABC334 E](ABC334/E.md) | Christmas Color Grid 1 | 塗ったマスのまわりに、いくつのかたまりがあるか | [E.py](ABC334/E.py) |
| [ABC334 F](ABC334/F.md) | Christmas Present 2 | 直前にもどった場所を、範囲の最小値で選ぶ | [F.py](ABC334/F.py) |
| [ABC334 G](ABC334/G.md) | Christmas Color Grid 2 | 取り除くと、いくつに分かれるか（関節点） | [G.py](ABC334/G.py) |
| [ABC335 A](ABC335/A.md) | 202<s>3</s> | 最後の1文字を変える | [A.py](ABC335/A.py) |
| [ABC335 B](ABC335/B.md) | Tetrahedral Number | 3重の繰り返し | [B.py](ABC335/B.py) |
| [ABC335 C](ABC335/C.md) | Loong Tracking | 頭の移動の記録だけを残す | [C.py](ABC335/C.py) |
| [ABC335 D](ABC335/D.md) | Loong and Takahashi | 外側からうずまきに進む | [D.py](ABC335/D.py) |
| [ABC335 E](ABC335/E.md) | Non-Decreasing Colorful Path | 小さい値の頂点から順に、種類数を広げる | [E.py](ABC335/E.py) |
| [ABC335 F](ABC335/F.md) | Hop Sugoroku | 同じ道筋の合計を使い回す | [F.py](ABC335/F.py) |
| [ABC335 G](ABC335/G.md) | Discrete Logarithm Problems | 位数（元にもどるまでの回数）で判定する | [G.py](ABC335/G.py) |
| [ABC336 A](ABC336/A.md) | Long Loong | o をくり返す | [A.py](ABC336/A.py) |
| [ABC336 B](ABC336/B.md) | CTZ | 2 で割れる回数 | [B.py](ABC336/B.py) |
| [ABC336 C](ABC336/C.md) | Even Digits | 5進法で書いて、2倍する | [C.py](ABC336/C.py) |
| [ABC336 D](ABC336/D.md) | Pyramid | 左からの山と、右からの山の小さい方 | [D.py](ABC336/D.py) |
| [ABC336 E](ABC336/E.md) | Digit Sum Divisible | 桁の合計を先に決める桁 DP | [E.py](ABC336/E.py) |
| [ABC336 F](ABC336/F.md) | Rotation Puzzle | 始まりと終わりの両方から10回ずつ | [F.py](ABC336/F.py) |
| [ABC336 G](ABC336/G.md) | 16 Integers | 一筆書きの個数を数える（BEST の定理） | [G.py](ABC336/G.py) |
| [ABC337 A](ABC337/A.md) | Scoreboard | 合計をくらべる | [A.py](ABC337/A.py) |
| [ABC337 B](ABC337/B.md) | Extended ABC | 並べ替えても変わらないか | [B.py](ABC337/B.py) |
| [ABC337 C](ABC337/C.md) | Lining Up 2 | 「自分の後ろの人」の表を作る | [C.py](ABC337/C.py) |
| [ABC337 D](ABC337/D.md) | Cheating Gomoku Narabe | 長さ K の窓の中の、x と . を数える | [D.py](ABC337/D.py) |
| [ABC337 E](ABC337/E.md) | Bad Juice | ジュースの番号を2進法で書く | [E.py](ABC337/E.py) |
| [ABC337 F](ABC337/F.md) | Usual Color Ball Problems | 列を2回つなげ、K 個ずつの「箱の始まり」に注目する | [F.py](ABC337/F.py) |
| [ABC337 G](ABC337/G.md) | Tree Inversion | 部分木の中の個数を、根を動かして足す | [G.py](ABC337/G.py) |
| [ABC338 A](ABC338/A.md) | Capitalized? | 先頭だけ大文字か | [A.py](ABC338/A.py) |
| [ABC338 B](ABC338/B.md) | Frequency | 個数の最大で、早い文字 | [B.py](ABC338/B.py) |
| [ABC338 C](ABC338/C.md) | Leftover Recipes | 料理 A の人数を全部試す | [C.py](ABC338/C.py) |
| [ABC338 D](ABC338/D.md) | Island Tour | 橋ごとの「封鎖したときの長さ」を差分で足す | [D.py](ABC338/D.py) |
| [ABC338 E](ABC338/E.md) | Chords | かっこの対応と同じ | [E.py](ABC338/E.py) |
| [ABC338 F](ABC338/F.md) | Negative Traveling Salesman | 全部の頂点間の最短距離 + 巡回セールスマン | [F.py](ABC338/F.py) |
| [ABC338 G](ABC338/G.md) | evall | 始まりの場所をまとめて、左から計算する | [G.py](ABC338/G.py) |
| [ABC339 A](ABC339/A.md) | TLD | 最後の点より後ろ | [A.py](ABC339/A.py) |
| [ABC339 B](ABC339/B.md) | Langton's Takahashi | 書かれた通りに動かす | [B.py](ABC339/B.py) |
| [ABC339 C](ABC339/C.md) | Perfect Bus | 一番少ないときに 0 人にする | [C.py](ABC339/C.py) |
| [ABC339 D](ABC339/D.md) | Synchronized Players | 2人の位置の組を状態にする | [D.py](ABC339/D.py) |
| [ABC339 E](ABC339/E.md) | Smooth Subsequence | 値を番号にした DP を、区間最大で更新する | [E.py](ABC339/E.py) |
| [ABC339 F](ABC339/F.md) | Product Equality | 大きな数は、余りでくらべる | [F.py](ABC339/F.py) |
| [ABC339 G](ABC339/G.md) | Smaller Sum | 値の順に並べた表を、段ごとに持つ | [G.py](ABC339/G.py) |
| [ABC340 A](ABC340/A.md) | Arithmetic Progression | 等差数列を作る | [A.py](ABC340/A.py) |
| [ABC340 B](ABC340/B.md) | Append | 後ろから k 番目 | [B.py](ABC340/B.py) |
| [ABC340 C](ABC340/C.md) | Divide and Divide | 出てくる数は、とても少ない | [C.py](ABC340/C.py) |
| [ABC340 D](ABC340/D.md) | Super Takahashi Bros. | ステージを頂点、クリアを辺とする最短距離 | [D.py](ABC340/D.py) |
| [ABC340 E](ABC340/E.md) | Mancala 2 | 何周分かを全体に、余りを範囲に足す | [E.py](ABC340/E.py) |
| [ABC340 F](ABC340/F.md) | S = 1 | 面積の式と、拡張ユークリッドの互除法 | [F.py](ABC340/F.py) |
| [ABC340 G](ABC340/G.md) | Leaf Color | 色ごとに、関係する頂点だけの木を作る | [G.py](ABC340/G.py) |

## ABC341～350

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC341 A](ABC341/A.md) | Print 341 | 10 をくり返す | [A.py](ABC341/A.py) |
| [ABC341 B](ABC341/B.md) | Foreign Exchange | 前から全部両替する | [B.py](ABC341/B.py) |
| [ABC341 C](ABC341/C.md) | Takahashi Gets Lost | スタートのマスを全部試す | [C.py](ABC341/C.py) |
| [ABC341 D](ABC341/D.md) | Only one of two | X 以下の個数を数えて、二分探索 | [D.py](ABC341/D.py) |
| [ABC341 E](ABC341/E.md) | Alternating String | 「隣と同じか」だけを見る | [E.py](ABC341/E.py) |
| [ABC341 F](ABC341/F.md) | Breakdown | 軽い頂点から順に、ナップサック | [F.py](ABC341/F.py) |
| [ABC341 G](ABC341/G.md) | Highest Ratio | 累積和の点の、上側の凸包 | [G.py](ABC341/G.py) |
| [ABC342 A](ABC342/A.md) | Yay! | 1回だけの文字 | [A.py](ABC342/A.py) |
| [ABC342 B](ABC342/B.md) | Which is ahead? | 場所をくらべる | [B.py](ABC342/B.py) |
| [ABC342 C](ABC342/C.md) | Many Replacement | 26文字の行き先だけを更新する | [C.py](ABC342/C.py) |
| [ABC342 D](ABC342/D.md) | Square Pair | 平方数の部分を取り除いて、同じものを数える | [D.py](ABC342/D.py) |
| [ABC342 E](ABC342/E.md) | Last Train | 終点から逆向きに、遅く出発できる順に | [E.py](ABC342/E.py) |
| [ABC342 F](ABC342/F.md) | Black Jack | ディーラーの確率を先に求め、x の大きい方から決める | [F.py](ABC342/F.py) |
| [ABC342 G](ABC342/G.md) | Retroactive Range Chmax | 区間に「取り消せるヒープ」を持たせる | [G.py](ABC342/G.py) |
| [ABC343 A](ABC343/A.md) | Wrong Answer | 違うものを1つ | [A.py](ABC343/A.py) |
| [ABC343 B](ABC343/B.md) | Adjacency Matrix | 1 の場所を並べる | [B.py](ABC343/B.py) |
| [ABC343 C](ABC343/C.md) | 343 | 3乗する前の数を全部試す | [C.py](ABC343/C.py) |
| [ABC343 D](ABC343/D.md) | Diversity of Scores | 得点ごとに、その得点の人数を数える | [D.py](ABC343/D.py) |
| [ABC343 E](ABC343/E.md) | 7x7x7 | 1つ目を固定して、残りの2つを動かす | [E.py](ABC343/E.py) |
| [ABC343 F](ABC343/F.md) | Second Largest Query | 1番目と2番目の値を、個数といっしょに持つ | [F.py](ABC343/F.py) |
| [ABC343 G](ABC343/G.md) | Compress Strings | 重なる長さを求めて、つなぐ順番のビット DP | [G.py](ABC343/G.py) |
| [ABC344 A](ABC344/A.md) | Spoiler | 両はしの部分だけ残す | [A.py](ABC344/A.py) |
| [ABC344 B](ABC344/B.md) | Delimiter | 0 が来るまで読む | [B.py](ABC344/B.py) |
| [ABC344 C](ABC344/C.md) | A+B+C | 作れる合計を全部、集合に入れておく | [C.py](ABC344/C.py) |
| [ABC344 D](ABC344/D.md) | String Bags | 袋ごとに、T の何文字目まで作れたか | [D.py](ABC344/D.py) |
| [ABC344 E](ABC344/E.md) | Insert or Erase | 前と後ろの相手だけを覚える | [E.py](ABC344/E.py) |
| [ABC344 F](ABC344/F.md) | Earn to Advance | どこで一番多くかせぐかで状態を分ける | [F.py](ABC344/F.py) |
| [ABC344 G](ABC344/G.md) | Points and Comparison | かたまりの中で、あいまいな所だけ直接調べる | [G.py](ABC344/G.py) |
| [ABC345 A](ABC345/A.md) | Leftrightarrow | 決まった形と同じか | [A.py](ABC345/A.py) |
| [ABC345 B](ABC345/B.md) | Integer Division Returns | 大きい方への切り上げ | [B.py](ABC345/B.py) |
| [ABC345 C](ABC345/C.md) | One Time Swap | 違う文字の組は、全部違う結果になる | [C.py](ABC345/C.py) |
| [ABC345 D](ABC345/D.md) | Tiling | 左上から順に、空いたマスを埋める | [D.py](ABC345/D.py) |
| [ABC345 E](ABC345/E.md) | Colorful Subsequence | 直前に残したボールとの間を、何個取り除くか | [E.py](ABC345/E.py) |
| [ABC345 F](ABC345/F.md) | Many Lamps | 全域木の葉から、1つずつつけていく | [F.py](ABC345/F.py) |
| [ABC345 G](ABC345/G.md) | Sugoroku 5 | 多項式の累乗の、決まった次数の係数を全部求める | [G.py](ABC345/G.py) |
| [ABC346 A](ABC346/A.md) | Adjacent Product | となり同士を掛ける | [A.py](ABC346/A.py) |
| [ABC346 B](ABC346/B.md) | Piano | 始まりの場所は 12 通り | [B.py](ABC346/B.py) |
| [ABC346 C](ABC346/C.md) | Σ | 1〜K の合計から、現れたものを引く | [C.py](ABC346/C.py) |
| [ABC346 D](ABC346/D.md) | Gomamayo Sequence | そろう場所を決めて、左右の累積和をつなぐ | [D.py](ABC346/D.py) |
| [ABC346 E](ABC346/E.md) | Paint | 最後の操作から逆に見る | [E.py](ABC346/E.py) |
| [ABC346 F](ABC346/F.md) | SSttrriinngg in StringString | k を二分探索。文字の個数で一気に進む | [F.py](ABC346/F.py) |
| [ABC346 G](ABC346/G.md) | Alone | 「1度だけ」の範囲は長方形になる | [G.py](ABC346/G.py) |
| [ABC347 A](ABC347/A.md) | Divisible | 倍数だけ割る | [A.py](ABC347/A.py) |
| [ABC347 B](ABC347/B.md) | Substring | 部分文字列を集合に入れる | [B.py](ABC347/B.py) |
| [ABC347 C](ABC347/C.md) | Ideal Holidays | 1周の円に置いて、すき間を探す | [C.py](ABC347/C.py) |
| [ABC347 D](ABC347/D.md) | Popcount and XOR | C のビットを X と Y に分け、残りは両方に置く | [D.py](ABC347/D.py) |
| [ABC347 E](ABC347/E.md) | Set Add Query | 集合の大きさの累積和の、差を足す | [E.py](ABC347/E.py) |
| [ABC347 F](ABC347/F.md) | Non-overlapping Squares | 3つの正方形は、直線で分けられる | [F.py](ABC347/F.py) |
| [ABC347 G](ABC347/G.md) | Grid Coloring 2 | 凸な差のコストは、最小カットで解ける | [G.py](ABC347/G.py) |
| [ABC348 A](ABC348/A.md) | Penalty Kick | 3の倍数だけ変える | [A.py](ABC348/A.py) |
| [ABC348 B](ABC348/B.md) | Farthest Point | 一番遠い点 | [B.py](ABC348/B.py) |
| [ABC348 C](ABC348/C.md) | Colorful Beans | 色ごとの最小値の、最大 | [C.py](ABC348/C.py) |
| [ABC348 D](ABC348/D.md) | Medicines on Grid | 薬から薬へ、届くかどうかのグラフ | [D.py](ABC348/D.py) |
| [ABC348 E](ABC348/E.md) | Minimize Sum of Distances | 根を動かしながら合計を直す | [E.py](ABC348/E.py) |
| [ABC348 F](ABC348/F.md) | Oddly Similar | 偶数か奇数かだけを、ビットでまとめて計算 | [F.py](ABC348/F.py) |
| [ABC348 G](ABC348/G.md) | Max (Sum - Max) | B の順に並べて、最大を1つ決める | [G.py](ABC348/G.py) |
| [ABC349 A](ABC349/A.md) | Zero Sum Game | 合計はいつも 0 | [A.py](ABC349/A.py) |
| [ABC349 B](ABC349/B.md) | Commencement | 個数の個数を数える | [B.py](ABC349/B.py) |
| [ABC349 C](ABC349/C.md) | Airport Code | 部分列を前から順に探す | [C.py](ABC349/C.py) |
| [ABC349 D](ABC349/D.md) | Divide Interval | 左から、できるだけ長いものを取る | [D.py](ABC349/D.py) |
| [ABC349 E](ABC349/E.md) | Weighted Tic-Tac-Toe | 盤面を全部調べるゲーム | [E.py](ABC349/E.py) |
| [ABC349 F](ABC349/F.md) | Subsequence LCM | 素因数ごとに「足りているか」をビットにする | [F.py](ABC349/F.py) |
| [ABC349 G](ABC349/G.md) | Palindrome Construction | 回文の半径から、等しい場所と違う場所を決める | [G.py](ABC349/G.py) |
| [ABC350 A](ABC350/A.md) | Past ABCs | 番号の範囲と欠番 | [A.py](ABC350/A.py) |
| [ABC350 B](ABC350/B.md) | Dentist Aoki | あるとないを入れかえる | [B.py](ABC350/B.py) |
| [ABC350 C](ABC350/C.md) | Sort | 小さい番号から、正しい場所に持ってくる | [C.py](ABC350/C.py) |
| [ABC350 D](ABC350/D.md) | New Friends | かたまりごとに、全員が友達になる | [D.py](ABC350/D.py) |
| [ABC350 E](ABC350/E.md) | Toward 0 | 変わらない目（1）を式から取り除く | [E.py](ABC350/E.py) |
| [ABC350 F](ABC350/F.md) | Transpose | かっこを、読む向きの切りかえと見る | [F.py](ABC350/F.py) |
| [ABC350 G](ABC350/G.md) | Mediator | 小さい方の親を付けかえて、根のある木を保つ | [G.py](ABC350/G.py) |

## ABC351～360

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC351 A](ABC351/A.md) | The bottom of the ninth | 差より1点多く | [A.py](ABC351/A.py) |
| [ABC351 B](ABC351/B.md) | Spot the Difference | 違う場所を探す | [B.py](ABC351/B.py) |
| [ABC351 C](ABC351/C.md) | Merge the balls | スタックの一番上と同じなら合体 | [C.py](ABC351/C.py) |
| [ABC351 D](ABC351/D.md) | Grid and Magnet | 止まるマスは、何度でも数えられる | [D.py](ABC351/D.py) |
| [ABC351 E](ABC351/E.md) | Jump Distance Sum | 45度回して、縦と横を別々に足す | [E.py](ABC351/E.py) |
| [ABC351 F](ABC351/F.md) | Double Sum | 左にある小さい数の、個数と合計 | [F.py](ABC351/F.py) |
| [ABC351 G](ABC351/G.md) | Hash on Tree | 重い子の道に沿った「掛けて足す」を合成する | [G.py](ABC351/G.py) |
| [ABC352 A](ABC352/A.md) | AtCoder Line | 間にあるか | [A.py](ABC352/A.py) |
| [ABC352 B](ABC352/B.md) | Typing | 2つの文字列を順に合わせる | [B.py](ABC352/B.py) |
| [ABC352 C](ABC352/C.md) | Standing On The Shoulders | 一番上の1人だけ、頭の高さが使える | [C.py](ABC352/C.py) |
| [ABC352 D](ABC352/D.md) | Permutation Subsequence | 場所の列の、長さ K の窓 | [D.py](ABC352/D.py) |
| [ABC352 E](ABC352/E.md) | Clique Connect | 全部つなぐ代わりに、一列につなぐ | [E.py](ABC352/E.py) |
| [ABC352 F](ABC352/F.md) | Estimate Order | 差が分かっている人を、かたまりのまま動かす | [F.py](ABC352/F.py) |
| [ABC352 G](ABC352/G.md) | Socks 3 | まだ終わっていない確率を、回数ごとに足す | [G.py](ABC352/G.py) |
| [ABC353 A](ABC353/A.md) | Buildings | 最初に高いビル | [A.py](ABC353/A.py) |
| [ABC353 B](ABC353/B.md) | AtCoder Amusement Park | 席が足りなければ出発 | [B.py](ABC353/B.py) |
| [ABC353 C](ABC353/C.md) | Sigma Problem | 10^8 をこえる組の数だけ引く | [C.py](ABC353/C.py) |
| [ABC353 D](ABC353/D.md) | Another Sigma Problem | 右の数の桁数ごとに、左の合計をずらす | [D.py](ABC353/D.py) |
| [ABC353 E](ABC353/E.md) | Yet Another Sigma Problem | トライ木の頂点ごとに、通る組の数を数える | [E.py](ABC353/E.py) |
| [ABC353 F](ABC353/F.md) | Tile Distance | 大きいタイルの間を、斜めに渡っていく | [F.py](ABC353/F.py) |
| [ABC353 G](ABC353/G.md) | Merchant Takahashi | 左から来るか、右から来るかで最大を分ける | [G.py](ABC353/G.py) |
| [ABC354 A](ABC354/A.md) | Exponential Plant | 倍々に伸びる高さ | [A.py](ABC354/A.py) |
| [ABC354 B](ABC354/B.md) | AtCoder Janken 2 | 名前順に番号をつける | [B.py](ABC354/B.py) |
| [ABC354 C](ABC354/C.md) | AtCoder Magics | 強い順に見て、コストの最小とくらべる | [C.py](ABC354/C.py) |
| [ABC354 D](ABC354/D.md) | AtCoder Wallpaper | 4×2 のくり返しに分ける | [D.py](ABC354/D.py) |
| [ABC354 E](ABC354/E.md) | Remove Pairs | 残っているカードの集合で、勝ち負けを決める | [E.py](ABC354/E.py) |
| [ABC354 F](ABC354/F.md) | Useless for LIS | 左からの長さと右からの長さを足す | [F.py](ABC354/F.py) |
| [ABC354 G](ABC354/G.md) | Select Strings | 比べられない集まりの最大の重みは、最大流で求める | [G.py](ABC354/G.py) |
| [ABC355 A](ABC355/A.md) | Who Ate the Cake? | 残りの1人 | [A.py](ABC355/A.py) |
| [ABC355 B](ABC355/B.md) | Piano 2 | 並べてとなりを見る | [B.py](ABC355/B.py) |
| [ABC355 C](ABC355/C.md) | Bingo 2 | 行・列・斜めごとに、印の個数を数える | [C.py](ABC355/C.py) |
| [ABC355 D](ABC355/D.md) | Intersecting Intervals | 重ならない組を数えて引く | [D.py](ABC355/D.py) |
| [ABC355 E](ABC355/E.md) | Guess the Sum | 区間を矢印と見て、最短の道を探す | [E.py](ABC355/E.py) |
| [ABC355 F](ABC355/F.md) | MST Query | 重みが10種類なので、UnionFind も10個 | [F.py](ABC355/F.py) |
| [ABC355 G](ABC355/G.md) | Baseball | 個数の制限を、1つ選ぶごとの料金に変える（エイリアンDP） | [G.py](ABC355/G.py) |
| [ABC356 A](ABC356/A.md) | Subsegment Reverse | 一部だけ逆にする | [A.py](ABC356/A.py) |
| [ABC356 B](ABC356/B.md) | Nutrients | 栄養素ごとの合計 | [B.py](ABC356/B.py) |
| [ABC356 C](ABC356/C.md) | Keys | 正しい鍵の組み合わせを全部試す | [C.py](ABC356/C.py) |
| [ABC356 D](ABC356/D.md) | Masked Popcount | ビットごとに、1 になる回数を数える | [D.py](ABC356/D.py) |
| [ABC356 E](ABC356/E.md) | Max/Min | 商が k 以上になるものを、倍数ごとに数える | [E.py](ABC356/E.py) |
| [ABC356 F](ABC356/F.md) | Distance Component Size Query | 切れ目になる要素を、別の BIT で管理する | [F.py](ABC356/F.py) |
| [ABC356 G](ABC356/G.md) | Freestyle | 泳ぎ方を平面の点と見て、凸包との交点を求める | [G.py](ABC356/G.py) |
| [ABC357 A](ABC357/A.md) | Sanitize Hands | 足りなくなるまで引く | [A.py](ABC357/A.py) |
| [ABC357 B](ABC357/B.md) | Uppercase and Lowercase | 多い方にそろえる | [B.py](ABC357/B.py) |
| [ABC357 C](ABC357/C.md) | Sierpinski carpet | 小さいカーペットを9つ並べる | [C.py](ABC357/C.py) |
| [ABC357 D](ABC357/D.md) | 88888888 | 桁をずらした等比数列の合計 | [D.py](ABC357/D.py) |
| [ABC357 E](ABC357/E.md) | Reachability in Functional Graph | 輪に入るまでは、次の頂点の答え + 1 | [E.py](ABC357/E.py) |
| [ABC357 F](ABC357/F.md) | Two Sequence Queries | 3つの合計を持つ遅延セグメント木 | [F.py](ABC357/F.py) |
| [ABC357 G](ABC357/G.md) | Stair-like Grid | 外に出る場所を、割り算で求める | [G.py](ABC357/G.py) |
| [ABC358 A](ABC358/A.md) | Welcome to AtCoder Land | 2つとも同じか | [A.py](ABC358/A.py) |
| [ABC358 B](ABC358/B.md) | Ticket Counter | 前の人が終わる時刻とくらべる | [B.py](ABC358/B.py) |
| [ABC358 C](ABC358/C.md) | Popcorn | 売り場の選び方を全部試す | [C.py](ABC358/C.py) |
| [ABC358 D](ABC358/D.md) | Souvenirs | 小さい順に、足りる最初の箱を渡す | [D.py](ABC358/D.py) |
| [ABC358 E](ABC358/E.md) | Alphabet Tiles | 文字の種類ごとに、置く場所を選ぶ | [E.py](ABC358/E.py) |
| [ABC358 F](ABC358/F.md) | Easiest Maze | まっすぐな道を、2マスずつのばす | [F.py](ABC358/F.py) |
| [ABC358 G](ABC358/G.md) | AtCoder Tour | よいマスに着いたら、ずっと動かない | [G.py](ABC358/G.py) |
| [ABC359 A](ABC359/A.md) | Count Takahashi | 個数を数える | [A.py](ABC359/A.py) |
| [ABC359 B](ABC359/B.md) | Couples | 1つ飛ばしで同じ色 | [B.py](ABC359/B.py) |
| [ABC359 C](ABC359/C.md) | Tile Distance 2 | タイルの左はしにそろえてから数える | [C.py](ABC359/C.py) |
| [ABC359 D](ABC359/D.md) | Avoid K Palindrome | 最後の K−1 文字だけ覚える | [D.py](ABC359/D.py) |
| [ABC359 E](ABC359/E.md) | Water Tank | 前にある、もっと高い板まで水がたまる | [E.py](ABC359/E.py) |
| [ABC359 F](ABC359/F.md) | Tree Degree Optimization | 次数を1つずつ、安い順に増やす | [F.py](ABC359/F.py) |
| [ABC359 G](ABC359/G.md) | Sum of Tree Distance | 辺ごとに、両側の同じ色の個数を掛ける | [G.py](ABC359/G.py) |
| [ABC360 A](ABC360/A.md) | A Healthy Breakfast | 左にあるか | [A.py](ABC360/A.py) |
| [ABC360 B](ABC360/B.md) | Vertical Reading | 何文字かおきに読む | [B.py](ABC360/B.py) |
| [ABC360 C](ABC360/C.md) | Move It | 箱ごとに、一番重い荷物だけ残す | [C.py](ABC360/C.py) |
| [ABC360 D](ABC360/D.md) | Ghost Ants | 右向きのアリごとに、出会う左向きのアリを数える | [D.py](ABC360/D.py) |
| [ABC360 E](ABC360/E.md) | Random Swaps of Balls | 「左はしにいる」と「それ以外」の2つだけ | [E.py](ABC360/E.py) |
| [ABC360 F](ABC360/F.md) | InterSections | l を動かしながら、r ごとの交差の数を持つ | [F.py](ABC360/F.py) |
| [ABC360 G](ABC360/G.md) | Suitable Edit for LIS | 変える要素の左と右を、大きさ2以上あけてつなぐ | [G.py](ABC360/G.py) |

## ABC361～370

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC361 A](ABC361/A.md) | Insert | 間に入れる | [A.py](ABC361/A.py) |
| [ABC361 B](ABC361/B.md) | Intersection of Cuboids | 3つの方向の重なり | [B.py](ABC361/B.py) |
| [ABC361 C](ABC361/C.md) | Make Them Narrow | 残すのは、並べたときに連続する部分 | [C.py](ABC361/C.py) |
| [ABC361 D](ABC361/D.md) | Go Stone Puzzle | 石の並びを頂点として、幅優先探索 | [D.py](ABC361/D.py) |
| [ABC361 E](ABC361/E.md) | Tree and Hamilton Path 2 | 全部往復して、一番長い道だけ片道にする | [E.py](ABC361/E.py) |
| [ABC361 F](ABC361/F.md) | x = a^b | 2乗だけ別に数えて、3乗以上は書き出す | [F.py](ABC361/F.py) |
| [ABC361 G](ABC361/G.md) | Go Territory | 石のない区間を、1つのかたまりとして UnionFind でつなぐ | [G.py](ABC361/G.py) |
| [ABC362 A](ABC362/A.md) | Buy a Pen | 使えない色を除いた最小 | [A.py](ABC362/A.py) |
| [ABC362 B](ABC362/B.md) | Right Triangle | 三平方の定理 | [B.py](ABC362/B.py) |
| [ABC362 C](ABC362/C.md) | Sum = 0 | 全部最小にしてから、足りない分を足す | [C.py](ABC362/C.py) |
| [ABC362 D](ABC362/D.md) | Shortest Path 3 | 頂点の重みを、入ってくる辺に足す | [D.py](ABC362/D.py) |
| [ABC362 E](ABC362/E.md) | Count Arithmetic Subsequences | 最後の要素と差と長さで数える | [E.py](ABC362/E.py) |
| [ABC362 F](ABC362/F.md) | Perfect Matching on a Tree | 重心を通る組を作る | [F.py](ABC362/F.py) |
| [ABC362 G](ABC362/G.md) | Count Substring Query | 質問の文字列を全部まとめて、S を1回だけ流す | [G.py](ABC362/G.py) |
| [ABC363 A](ABC363/A.md) | Piling Up | 次の100の倍数まで | [A.py](ABC363/A.py) |
| [ABC363 B](ABC363/B.md) | Japanese Cursed Doll | P 番目に長い人だけを見る | [B.py](ABC363/B.py) |
| [ABC363 C](ABC363/C.md) | Avoid K Palindrome 2 | 1文字ずつ並べて、回文ができたらやめる | [C.py](ABC363/C.py) |
| [ABC363 D](ABC363/D.md) | Palindromic Number | 桁数を決めてから、前半を決める | [D.py](ABC363/D.py) |
| [ABC363 E](ABC363/E.md) | Sinking Land | 沈む年ごとに、マスを入れ物に分ける | [E.py](ABC363/E.py) |
| [ABC363 F](ABC363/F.md) | Palindromic Expression | 両はしの数を1組決めて、残りを同じ方法で解く | [F.py](ABC363/F.py) |
| [ABC363 G](ABC363/G.md) | Dynamic Scheduling | 1つ変えるたびに、選んだ仕事を1つだけ入れかえる | [G.py](ABC363/G.py) |
| [ABC364 A](ABC364/A.md) | Glutton Takahashi | 甘いものが続くか | [A.py](ABC364/A.py) |
| [ABC364 B](ABC364/B.md) | Grid Walk | 動けるときだけ動く | [B.py](ABC364/B.py) |
| [ABC364 C](ABC364/C.md) | Minimum Glutton | 甘さだけ、しょっぱさだけで考える | [C.py](ABC364/C.py) |
| [ABC364 D](ABC364/D.md) | K-th Nearest | 近い K 個は、並べた列の連続する部分 | [D.py](ABC364/D.py) |
| [ABC364 E](ABC364/E.md) | Maximum Glutton | 個数と甘さを決めて、しょっぱさを最小にする | [E.py](ABC364/E.py) |
| [ABC364 F](ABC364/F.md) | Range Connect MST | 隣同士がもうつながっている所を飛ばす | [F.py](ABC364/F.py) |
| [ABC364 G](ABC364/G.md) | Last Major City | 主要な頂点の集合ごとに、つなぐ最小の重みを求める | [G.py](ABC364/G.py) |
| [ABC365 A](ABC365/A.md) | Leap Year | うるう年 | [A.py](ABC365/A.py) |
| [ABC365 B](ABC365/B.md) | Second Best | 2番目に大きいものの場所 | [B.py](ABC365/B.py) |
| [ABC365 C](ABC365/C.md) | Transportation Expenses | 上限を決めれば合計が分かるので、二分探索 | [C.py](ABC365/C.py) |
| [ABC365 D](ABC365/D.md) | AtCoder Janken 3 | 前の回に出した手ごとに、勝った回数を持つ | [D.py](ABC365/D.py) |
| [ABC365 E](ABC365/E.md) | Xor Sigma Problem | ビットごとに、累積 XOR の違う組を数える | [E.py](ABC365/E.py) |
| [ABC365 F](ABC365/F.md) | Takahashi on Grid | 「通れる範囲にしぼって、ずらす」計算を2倍ずつ合成 | [F.py](ABC365/F.py) |
| [ABC365 G](ABC365/G.md) | AtCoder Office | 記録の多い人は1回で全員分、少ない人は直接くらべる | [G.py](ABC365/G.py) |
| [ABC366 A](ABC366/A.md) | Election 2 | 半分をこえたか | [A.py](ABC366/A.py) |
| [ABC366 B](ABC366/B.md) | Vertical Writing | 縦書きに直す | [B.py](ABC366/B.py) |
| [ABC366 C](ABC366/C.md) | Balls and Bag Query | 数ごとの個数と、種類の数 | [C.py](ABC366/C.py) |
| [ABC366 D](ABC366/D.md) | Cuboid Sum Query | 3次元の累積和 | [D.py](ABC366/D.py) |
| [ABC366 E](ABC366/E.md) | Manhattan Multifocal Ellipse | 縦と横に分けて、合わせて D 以下を数える | [E.py](ABC366/E.py) |
| [ABC366 F](ABC366/F.md) | Maximum Composition | 使う順番は、くらべる式で決まる | [F.py](ABC366/F.py) |
| [ABC366 G](ABC366/G.md) | XOR Neighbors | 連立方程式の答えの組を、ビットごとに割り当てる | [G.py](ABC366/G.py) |
| [ABC367 A](ABC367/A.md) | Shout Everyday | 1時間ずつ調べる | [A.py](ABC367/A.py) |
| [ABC367 B](ABC367/B.md) | Cut .0 | 後ろの 0 と点を取る | [B.py](ABC367/B.py) |
| [ABC367 C](ABC367/C.md) | Enumerate Sequences | 全部の組み合わせを、辞書順に作る | [C.py](ABC367/C.py) |
| [ABC367 D](ABC367/D.md) | Pedometer | 1周して、余りが同じ相手を数える | [D.py](ABC367/D.py) |
| [ABC367 E](ABC367/E.md) | Permute K times | 行き先の表を、2倍ずつ合成する | [E.py](ABC367/E.py) |
| [ABC367 F](ABC367/F.md) | Rearrange Query | 値ごとに乱数を割り当てて、合計をくらべる | [F.py](ABC367/F.py) |
| [ABC367 G](ABC367/G.md) | Sum of (XOR^K or 0) | 個数の余りも、アダマール変換の中で計算する | [G.py](ABC367/G.py) |
| [ABC368 A](ABC368/A.md) | Cut | 後ろの K 枚を前へ | [A.py](ABC368/A.py) |
| [ABC368 B](ABC368/B.md) | Decrease 2 max elements | 大きい2つを減らす | [B.py](ABC368/B.py) |
| [ABC368 C](ABC368/C.md) | Triple Attack | 3回で5ずつ、まとめて減らす | [C.py](ABC368/C.py) |
| [ABC368 D](ABC368/D.md) | Minimum Steiner Tree | 必要な頂点が下にも上にもある辺を数える | [D.py](ABC368/D.py) |
| [ABC368 E](ABC368/E.md) | Train Delay | 時刻の順に、街ごとの一番遅い到着を覚える | [E.py](ABC368/E.py) |
| [ABC368 F](ABC368/F.md) | Dividing Game | 素因数の個数を、石の数と見る | [F.py](ABC368/F.py) |
| [ABC368 G](ABC368/G.md) | Add and Multiply Queries | 掛ける方がよいのは、60回以下 | [G.py](ABC368/G.py) |
| [ABC369 A](ABC369/A.md) | 369 | 入れる場所は3つ | [A.py](ABC369/A.py) |
| [ABC369 B](ABC369/B.md) | Piano 3 | 左手と右手を別々に | [B.py](ABC369/B.py) |
| [ABC369 C](ABC369/C.md) | Count Arithmetic Subarrays | 差が同じ間は、左はしが変わらない | [C.py](ABC369/C.py) |
| [ABC369 D](ABC369/D.md) | Bonus EXP | 倒した回数の偶奇だけ覚える | [D.py](ABC369/D.py) |
| [ABC369 E](ABC369/E.md) | Sightseeing Tour | 通る橋の順番と向きを、ビット DP で決める | [E.py](ABC369/E.py) |
| [ABC369 F](ABC369/F.md) | Gather Coins | 行の順に並べて、列の最長増加部分列 | [F.py](ABC369/F.py) |
| [ABC369 G](ABC369/G.md) | As far as possible | 長い道から順に選ぶ | [G.py](ABC369/G.py) |
| [ABC370 A](ABC370/A.md) | Raise Both Hands | 片方だけか | [A.py](ABC370/A.py) |
| [ABC370 B](ABC370/B.md) | Binary Alchemy | 大きい方を行にする | [B.py](ABC370/B.py) |
| [ABC370 C](ABC370/C.md) | Word Ladder | 小さくする変更は前から、大きくする変更は後ろから | [C.py](ABC370/C.py) |
| [ABC370 D](ABC370/D.md) | Cross Explosion | なくなった壁を飛ばして、次の壁を見つける | [D.py](ABC370/D.py) |
| [ABC370 E](ABC370/E.md) | Avoid K Partition | 全部の合計から、合計が K のものを引く | [E.py](ABC370/E.py) |
| [ABC370 F](ABC370/F.md) | Cake Division | 二分探索の判定を、全部の始まりでまとめて行う | [F.py](ABC370/F.py) |
| [ABC370 G](ABC370/G.md) | Divisible by 3 | 約数の和が3で割れない数を、素数ごとに合計する | [G.py](ABC370/G.py) |

## ABC371～380

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC371 A](ABC371/A.md) | Jiro | 年上の人数を数える | [A.py](ABC371/A.py) |
| [ABC371 B](ABC371/B.md) | Taro | その家で初めての男の子 | [B.py](ABC371/B.py) |
| [ABC371 C](ABC371/C.md) | Make Isomorphic | 頂点の対応を全部試す | [C.py](ABC371/C.py) |
| [ABC371 D](ABC371/D.md) | 1D Country | 二分探索で範囲を見つけて、累積和 | [D.py](ABC371/D.py) |
| [ABC371 E](ABC371/E.md) | I Hate Sigma Problems | 「その種類の一番左」になる区間を数える | [E.py](ABC371/E.py) |
| [ABC371 F](ABC371/F.md) | Takahashi in Narrow Road | 番号の分だけずらして、同じ値のかたまりで動かす | [F.py](ABC371/F.py) |
| [ABC371 G](ABC371/G.md) | Lexicographically Smallest Permutation | 前の輪で決まった回り方と、矛盾しない中で最小 | [G.py](ABC371/G.py) |
| [ABC372 A](ABC372/A.md) | delete . | 点を消す | [A.py](ABC372/A.py) |
| [ABC372 B](ABC372/B.md) | 3^A | 3進数で考える | [B.py](ABC372/B.py) |
| [ABC372 C](ABC372/C.md) | Count ABC Again | 変えた文字のまわりだけ数え直す | [C.py](ABC372/C.py) |
| [ABC372 D](ABC372/D.md) | Buildings | 右から見て、見えているビルを積んでおく | [D.py](ABC372/D.py) |
| [ABC372 E](ABC372/E.md) | K-th Largest Connected Components | かたまりごとに、大きい方から10個だけ持つ | [E.py](ABC372/E.py) |
| [ABC372 F](ABC372/F.md) | Teleporting Takahashi 2 | 全体を1つ回して、増える分だけ足す | [F.py](ABC372/F.py) |
| [ABC372 G](ABC372/G.md) | Ax + By < C | 直線の一番低い所をつなげて、格子点を数える | [G.py](ABC372/G.py) |
| [ABC373 A](ABC373/A.md) | September | 長さと番号が同じか | [A.py](ABC373/A.py) |
| [ABC373 B](ABC373/B.md) | 1D Keyboard | A から順に場所をたどる | [B.py](ABC373/B.py) |
| [ABC373 C](ABC373/C.md) | Max Ai+Bj | それぞれの最大を足す | [C.py](ABC373/C.py) |
| [ABC373 D](ABC373/D.md) | Hidden Weights | 1つを 0 と決めて、辺をたどって決めていく | [D.py](ABC373/D.py) |
| [ABC373 E](ABC373/E.md) | How to Win the Election | 他の人が追いこすのに必要な票をくらべる | [E.py](ABC373/E.py) |
| [ABC373 F](ABC373/F.md) | Knapsack with Diminishing Values | 同じ重さをまとめてから、ナップサック | [F.py](ABC373/F.py) |
| [ABC373 G](ABC373/G.md) | No Cross Matching | 一番下の点から見て、数がつりあう所で分ける | [G.py](ABC373/G.py) |
| [ABC374 A](ABC374/A.md) | Takahashi san 2 | san で終わるか | [A.py](ABC374/A.py) |
| [ABC374 B](ABC374/B.md) | Unvarnished Report | 最初の違う場所 | [B.py](ABC374/B.py) |
| [ABC374 C](ABC374/C.md) | Separated Lunch | 分け方を全部試す | [C.py](ABC374/C.py) |
| [ABC374 D](ABC374/D.md) | Laser Marking | 線を描く順番と向きを全部試す | [D.py](ABC374/D.py) |
| [ABC374 E](ABC374/E.md) | Sensor Optimization Dilemma 2 | 効率の悪い方の機械は、少ししか使わない | [E.py](ABC374/E.py) |
| [ABC374 F](ABC374/F.md) | Shipping | 次に出荷できる日を状態にする | [F.py](ABC374/F.py) |
| [ABC374 G](ABC374/G.md) | Only One Product Name | 行き来できるものをまとめて、最小の道の数を求める | [G.py](ABC374/G.py) |
| [ABC375 A](ABC375/A.md) | Seats | 3文字の形を数える | [A.py](ABC375/A.py) |
| [ABC375 B](ABC375/B.md) | Traveling Takahashi Problem | 原点から原点まで | [B.py](ABC375/B.py) |
| [ABC375 C](ABC375/C.md) | Spiral Rotation | マスごとに、何回まわるかを数える | [C.py](ABC375/C.py) |
| [ABC375 D](ABC375/D.md) | ABA | 真ん中の位置を、両はしの差で数える | [D.py](ABC375/D.py) |
| [ABC375 E](ABC375/E.md) | 3 Team Division | 2つのチームの強さを状態にする | [E.py](ABC375/E.py) |
| [ABC375 F](ABC375/F.md) | Road Blocked | 逆から見て、道路を加えていく | [F.py](ABC375/F.py) |
| [ABC375 G](ABC375/G.md) | Road Blocked 2 | 最短の道の辺を、距離の区間として並べる | [G.py](ABC375/G.py) |
| [ABC376 A](ABC376/A.md) | Candy Button | 最後にもらった時刻を持つ | [A.py](ABC376/A.py) |
| [ABC376 B](ABC376/B.md) | Hands on Ring (Easy) | もう一方の手を通らない道 | [B.py](ABC376/B.py) |
| [ABC376 C](ABC376/C.md) | Prepare Another Box | 大きい順に合わせて、余った1つの大きさ | [C.py](ABC376/C.py) |
| [ABC376 D](ABC376/D.md) | Cycle | 1から出て、1にもどる辺を持つ頂点を探す | [D.py](ABC376/D.py) |
| [ABC376 E](ABC376/E.md) | Max × Sum | 最大の A を決めて、B の小さい K 個 | [E.py](ABC376/E.py) |
| [ABC376 F](ABC376/F.md) | Hands on Ring (Hard) | 指示された手の場所は決まるので、もう一方だけ覚える | [F.py](ABC376/F.py) |
| [ABC376 G](ABC376/G.md) | Treasure Hunting | 価値の割合が大きいかたまりを、親にくっつける | [G.py](ABC376/G.py) |
| [ABC377 A](ABC377/A.md) | Rearranging ABC | 並べ替えてくらべる | [A.py](ABC377/A.py) |
| [ABC377 B](ABC377/B.md) | Avoid Rook Attack | 使われていない行と列 | [B.py](ABC377/B.py) |
| [ABC377 C](ABC377/C.md) | Avoid Knight Attack | 取られるマスを集合に入れる | [C.py](ABC377/C.py) |
| [ABC377 D](ABC377/D.md) | Many Segments 2 | 右はしごとに、左はしの下限を持つ | [D.py](ABC377/D.py) |
| [ABC377 E](ABC377/E.md) | Permute K times 2 | 進む数が毎回2倍になる | [E.py](ABC377/E.py) |
| [ABC377 F](ABC377/F.md) | Avoid Queen Attack | 行と列を引いてから、斜めの線を1本ずつ引く | [F.py](ABC377/F.py) |
| [ABC377 G](ABC377/G.md) | Edit to Match | トライ木の頂点に、一番近い終わりを記録する | [G.py](ABC377/G.py) |
| [ABC378 A](ABC378/A.md) | Pairing | 色ごとの組の数 | [A.py](ABC378/A.py) |
| [ABC378 B](ABC378/B.md) | Garbage Collection | 次に余りが合う日 | [B.py](ABC378/B.py) |
| [ABC378 C](ABC378/C.md) | Repeating | 最後に出た場所を辞書で持つ | [C.py](ABC378/C.py) |
| [ABC378 D](ABC378/D.md) | Count Simple Paths | 全部のマスから、深さ優先探索 | [D.py](ABC378/D.py) |
| [ABC378 E](ABC378/E.md) | Mod Sigma Problem | 余りがマイナスになる組の数だけ M を足す | [E.py](ABC378/E.py) |
| [ABC378 F](ABC378/F.md) | Add One Edge 2 | 次数3のかたまりのまわりの、次数2の頂点 | [F.py](ABC378/F.py) |
| [ABC378 G](ABC378/G.md) | Everlasting LIDS | 長方形から角を1つ取ったヤング図形 | [G.py](ABC378/G.py) |
| [ABC379 A](ABC379/A.md) | Cyclic | 桁を回す | [A.py](ABC379/A.py) |
| [ABC379 B](ABC379/B.md) | Strawberries | 左から K 本ずつ使う | [B.py](ABC379/B.py) |
| [ABC379 C](ABC379/C.md) | Sowing Stones | 右から順に、空きの数を数える | [C.py](ABC379/C.py) |
| [ABC379 D](ABC379/D.md) | Home Garden | 高さではなく、植えた時刻を覚える | [D.py](ABC379/D.py) |
| [ABC379 E](ABC379/E.md) | Sum of All Substrings | 桁ごとの合計を求めて、最後に繰り上げる | [E.py](ABC379/E.py) |
| [ABC379 F](ABC379/F.md) | Buildings 2 | l から見えるもののうち、r より右のもの | [F.py](ABC379/F.py) |
| [ABC379 G](ABC379/G.md) | Count Grid 3-coloring | 短い方の幅の、色の並びを状態にする | [G.py](ABC379/G.py) |
| [ABC380 A](ABC380/A.md) | 123233 | 個数を調べる | [A.py](ABC380/A.py) |
| [ABC380 B](ABC380/B.md) | Hurdle Parsing | 区切りの間の長さ | [B.py](ABC380/B.py) |
| [ABC380 C](ABC380/C.md) | Move Segment | 0 と 1 のかたまりに分けて、入れかえる | [C.py](ABC380/C.py) |
| [ABC380 D](ABC380/D.md) | Strange Mirroring | 何回ひっくり返されたかは、1 のビットの数 | [D.py](ABC380/D.py) |
| [ABC380 E](ABC380/E.md) | 1D Bucket Tool | 同じ色の範囲を1つにまとめていく | [E.py](ABC380/E.py) |
| [ABC380 F](ABC380/F.md) | Exchange Game | 手札と場のカードの分かれ方を、全部調べる | [F.py](ABC380/F.py) |
| [ABC380 G](ABC380/G.md) | Another Shuffle Window | 窓の中の転倒数だけが、平均の値に変わる | [G.py](ABC380/G.py) |

## ABC381～390

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC381 A](ABC381/A.md) | 11/22 String | 正しい形を作ってくらべる | [A.py](ABC381/A.py) |
| [ABC381 B](ABC381/B.md) | 1122 String | 2文字ずつ見る | [B.py](ABC381/B.py) |
| [ABC381 C](ABC381/C.md) | 11/22 Substring | / の両側にのばす | [C.py](ABC381/C.py) |
| [ABC381 D](ABC381/D.md) | 1122 Substring | 2つずつの組で、しゃくとり | [D.py](ABC381/D.py) |
| [ABC381 E](ABC381/E.md) | 11/22 Subsequence | 真ん中の / を二分探索で選ぶ | [E.py](ABC381/E.py) |
| [ABC381 F](ABC381/F.md) | 1122 Subsequence | 使った値の集合ごとに、一番早い終わりを持つ | [F.py](ABC381/F.py) |
| [ABC381 G](ABC381/G.md) | Fibonacci Product | フィボナッチ型の数列の積を、√ずつに分けて計算 | [G.py](ABC381/G.py) |
| [ABC382 A](ABC382/A.md) | Daily Cookie | 1日に1つ空き箱が増える | [A.py](ABC382/A.py) |
| [ABC382 B](ABC382/B.md) | Daily Cookie 2 | 右から消していく | [B.py](ABC382/B.py) |
| [ABC382 C](ABC382/C.md) | Kaiten Sushi | 新しく食べられる美味しさが増えた所だけ見る | [C.py](ABC382/C.py) |
| [ABC382 D](ABC382/D.md) | Keep Distance | 残りの余裕を見ながら、深さ優先探索 | [D.py](ABC382/D.py) |
| [ABC382 E](ABC382/E.md) | Expansion Packs | 1パックで出るレアの枚数の確率を先に求める | [E.py](ABC382/E.py) |
| [ABC382 F](ABC382/F.md) | Falling Bars | 下にあるバーから順に、落ちる場所を決める | [F.py](ABC382/F.py) |
| [ABC382 G](ABC382/G.md) | Tile Distance 3 | ブロックの辺を点と見て、その間の距離を式にする | [G.py](ABC382/G.py) |
| [ABC383 A](ABC383/A.md) | Humidifier 1 | 減らしてから足す | [A.py](ABC383/A.py) |
| [ABC383 B](ABC383/B.md) | Humidifier 2 | 2つの場所を全部試す | [B.py](ABC383/B.py) |
| [ABC383 C](ABC383/C.md) | Humidifier 3 | 全部の加湿器から、同時に幅優先探索 | [C.py](ABC383/C.py) |
| [ABC383 D](ABC383/D.md) | 9 Divisors | 約数が 9 個になる形は2つだけ | [D.py](ABC383/D.py) |
| [ABC383 E](ABC383/E.md) | Sum of Max Matching | 辺を軽い順につないで、そのたびに組を作る | [E.py](ABC383/E.py) |
| [ABC383 F](ABC383/F.md) | Diversity | 色ごとにまとめて、最初の1個だけボーナス | [F.py](ABC383/F.py) |
| [ABC383 G](ABC383/G.md) | Bar Cover | 半分に分けて、凸な列を合わせる | [G.py](ABC383/G.py) |
| [ABC384 A](ABC384/A.md) | aaaadaa | 違う文字だけ変える | [A.py](ABC384/A.py) |
| [ABC384 B](ABC384/B.md) | ARC Division | 今のレートで判定する | [B.py](ABC384/B.py) |
| [ABC384 C](ABC384/C.md) | Perfect Standings | 31 通りの名前を作って並べ替える | [C.py](ABC384/C.py) |
| [ABC384 D](ABC384/D.md) | Repeated Sequence | 何周分かを引いて、2周分を調べる | [D.py](ABC384/D.py) |
| [ABC384 E](ABC384/E.md) | Takahashi is Slime 2 | 隣の一番弱いスライムから吸収する | [E.py](ABC384/E.py) |
| [ABC384 F](ABC384/F.md) | Double Sum 2 | 2^k で割り切れる組の合計の差を取る | [F.py](ABC384/F.py) |
| [ABC384 G](ABC384/G.md) | Abs Sum | 大きいかたまりに分けて、はしだけ別に計算 | [G.py](ABC384/G.py) |
| [ABC385 A](ABC385/A.md) | Equally | 3つの分け方 | [A.py](ABC385/A.py) |
| [ABC385 B](ABC385/B.md) | Santa Claus 1 | 通った家を集合に入れる | [B.py](ABC385/B.py) |
| [ABC385 C](ABC385/C.md) | Illuminate Buildings | 間隔を決めて、続く個数を数える | [C.py](ABC385/C.py) |
| [ABC385 D](ABC385/D.md) | Santa Claus 2 | 通った家を飛ばしながら進む | [D.py](ABC385/D.py) |
| [ABC385 E](ABC385/E.md) | Snowflake Tree | 中心を決めて、隣の頂点を次数の順に見る | [E.py](ABC385/E.py) |
| [ABC385 F](ABC385/F.md) | Visible Buildings | 隣同士の屋上を結ぶ線が、x = 0 と交わる高さ | [F.py](ABC385/F.py) |
| [ABC385 G](ABC385/G.md) | Counting Buildings | 一番高いビルで左右に分けて、スターリング数 | [G.py](ABC385/G.py) |
| [ABC386 A](ABC386/A.md) | Full House 2 | 種類が2つなら作れる | [A.py](ABC386/A.py) |
| [ABC386 B](ABC386/B.md) | Calculator | 00 をまとめて押す | [B.py](ABC386/B.py) |
| [ABC386 C](ABC386/C.md) | Operate 1 | 最初に違う所から後ろをくらべる | [C.py](ABC386/C.py) |
| [ABC386 D](ABC386/D.md) | Diagonal Separation | 白の右下に黒があったらだめ | [D.py](ABC386/D.py) |
| [ABC386 E](ABC386/E.md) | Maximize XOR | K が大きければ、選ばない方を選ぶ | [E.py](ABC386/E.py) |
| [ABC386 F](ABC386/F.md) | Operate K | 操作の回数ごとに、一番遠くまで進む | [F.py](ABC386/F.py) |
| [ABC386 G](ABC386/G.md) | Many MST | 重み t 以下の辺だけのグラフの、つながった部分の数 | [G.py](ABC386/G.py) |
| [ABC387 A](ABC387/A.md) | Happy New Year 2025 | 和の2乗 | [A.py](ABC387/A.py) |
| [ABC387 B](ABC387/B.md) | 9x9 Sum | 81 個を全部調べる | [B.py](ABC387/B.py) |
| [ABC387 C](ABC387/C.md) | Snake Numbers | 先頭の数字で分けて、残りの桁を数える | [C.py](ABC387/C.py) |
| [ABC387 D](ABC387/D.md) | Snaky Walk | 「次は縦か横か」も状態に入れる | [D.py](ABC387/D.py) |
| [ABC387 E](ABC387/E.md) | Digit Sum Divisible 2 | 桁の合計が 8 で、8 の倍数 | [E.py](ABC387/E.py) |
| [ABC387 F](ABC387/F.md) | Count Arrays | 輪は同じ値、残りは木の DP | [F.py](ABC387/F.py) |
| [ABC387 G](ABC387/G.md) | Prime Circuit | 奇数の素数の長さの輪が、頂点を共有しない | [G.py](ABC387/G.py) |
| [ABC388 A](ABC388/A.md) | ?UPC | 先頭の文字に続ける | [A.py](ABC388/A.py) |
| [ABC388 B](ABC388/B.md) | Heavy Snake | 日ごとに最大を求める | [B.py](ABC388/B.py) |
| [ABC388 C](ABC388/C.md) | Various Kagamimochi | 並んでいるので、二分探索 | [C.py](ABC388/C.py) |
| [ABC388 D](ABC388/D.md) | Coming of Age Celebration | 石を渡す年の範囲を、いもす法で足す | [D.py](ABC388/D.py) |
| [ABC388 E](ABC388/E.md) | Simultaneous Kagamimochi | 小さい半分と、大きい半分を組にする | [E.py](ABC388/E.py) |
| [ABC388 F](ABC388/F.md) | Dangerous Sugoroku | 直前 B マスに行けるかどうかを、ビットで持つ | [F.py](ABC388/F.py) |
| [ABC388 G](ABC388/G.md) | Simultaneous Kagamimochi 2 | K 組作れる条件を、区間の最大の式に直す | [G.py](ABC388/G.py) |
| [ABC389 A](ABC389/A.md) | 9x9 | 1文字目と3文字目を掛ける | [A.py](ABC389/A.py) |
| [ABC389 B](ABC389/B.md) | tcaF | 順に掛けて一致を探す | [B.py](ABC389/B.py) |
| [ABC389 C](ABC389/C.md) | Snake Queue | 座標を減らさずに、累積和で答える | [C.py](ABC389/C.py) |
| [ABC389 D](ABC389/D.md) | Squares in Circle | 列ごとに、入る正方形の数を数える | [D.py](ABC389/D.py) |
| [ABC389 E](ABC389/E.md) | Square Price | 1個ずつの値段に直して、上限を二分探索 | [E.py](ABC389/E.py) |
| [ABC389 F](ABC389/F.md) | Rated Range | 順番が変わらないので、範囲で 1 を足す | [F.py](ABC389/F.py) |
| [ABC389 G](ABC389/G.md) | Odd Even Graph | 距離ごとの層を重ねる。多項式は、点での値で計算 | [G.py](ABC389/G.py) |
| [ABC390 A](ABC390/A.md) | 12435 | 入れかえる場所は4つ | [A.py](ABC390/A.py) |
| [ABC390 B](ABC390/B.md) | Geometric Sequence | 割り算を掛け算に直す | [B.py](ABC390/B.py) |
| [ABC390 C](ABC390/C.md) | Paint to make a rectangle | 黒をちょうど囲む長方形を調べる | [C.py](ABC390/C.py) |
| [ABC390 D](ABC390/D.md) | Stone XOR | グループ分けを全部作る | [D.py](ABC390/D.py) |
| [ABC390 E](ABC390/E.md) | Vitamin Balance | ビタミンごとに DP して、目標の量を二分探索 | [E.py](ABC390/E.py) |
| [ABC390 F](ABC390/F.md) | Double Sum 3 | 値 v があって v + 1 がない区間を数える | [F.py](ABC390/F.py) |
| [ABC390 G](ABC390/G.md) | Permutation Concatenation | 後ろに並ぶ数の桁数を、母関数で数える | [G.py](ABC390/G.py) |

## ABC391～400

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC391 A](ABC391/A.md) | Lucky Direction | 1文字ずつ反対にする | [A.py](ABC391/A.py) |
| [ABC391 B](ABC391/B.md) | Seek Grid | 重ねる場所を全部試す | [B.py](ABC391/B.py) |
| [ABC391 C](ABC391/C.md) | Pigeonhole Query | 1羽から2羽、2羽から1羽になる時だけ数を変える | [C.py](ABC391/C.py) |
| [ABC391 D](ABC391/D.md) | Gravity | 列ごとの k 番目が、同時に消える | [D.py](ABC391/D.py) |
| [ABC391 E](ABC391/E.md) | Hierarchical Majority Vote | 多数決の木を、下から順に計算する | [E.py](ABC391/E.py) |
| [ABC391 F](ABC391/F.md) | K-th Largest Triplet | 大きい候補から順に、K 個取り出す | [F.py](ABC391/F.py) |
| [ABC391 G](ABC391/G.md) | Many LCS | LCS の表の増え方を、ビットで状態にする | [G.py](ABC391/G.py) |
| [ABC392 A](ABC392/A.md) | Shuffled Equation | 一番大きいものが積 | [A.py](ABC392/A.py) |
| [ABC392 B](ABC392/B.md) | Who is Missing? | ないものを順に集める | [B.py](ABC392/B.py) |
| [ABC392 C](ABC392/C.md) | Bib | ゼッケンの番号から人を探す | [C.py](ABC392/C.py) |
| [ABC392 D](ABC392/D.md) | Doubles | 目ごとの確率の積を足す | [D.py](ABC392/D.py) |
| [ABC392 E](ABC392/E.md) | Cables and Servers | あまったケーブルを、別のかたまりへつなぐ | [E.py](ABC392/E.py) |
| [ABC392 F](ABC392/F.md) | Insert | 後ろから見ると、最後の場所が決まる | [F.py](ABC392/F.py) |
| [ABC392 G](ABC392/G.md) | Fine Triplets | 真ん中の2倍が、両はしの和 | [G.py](ABC392/G.py) |
| [ABC393 A](ABC393/A.md) | Poisonous Oyster | 2人の情報で4通り | [A.py](ABC393/A.py) |
| [ABC393 B](ABC393/B.md) | A..B..C | 間かくを決めて数える | [B.py](ABC393/B.py) |
| [ABC393 C](ABC393/C.md) | Make it Simple | 辺を集合に入れて、残った数を引く | [C.py](ABC393/C.py) |
| [ABC393 D](ABC393/D.md) | Swap to Gather | 真ん中の 1 に集める | [D.py](ABC393/D.py) |
| [ABC393 E](ABC393/E.md) | GCD of Subset | 約数ごとに、倍数の個数を数える | [E.py](ABC393/E.py) |
| [ABC393 F](ABC393/F.md) | Prefix LIS Query | 最長増加部分列の表を、質問の時点で見る | [F.py](ABC393/F.py) |
| [ABC393 G](ABC393/G.md) | Unevenness | 高さごとの最小カットと、コストの直線での混ぜ合わせ | [G.py](ABC393/G.py) |
| [ABC394 A](ABC394/A.md) | 22222 | 2 だけを残す | [A.py](ABC394/A.py) |
| [ABC394 B](ABC394/B.md) | cat | 長さの順に並べる | [B.py](ABC394/B.py) |
| [ABC394 C](ABC394/C.md) | Debug | W が並んだ所をまとめて変える | [C.py](ABC394/C.py) |
| [ABC394 D](ABC394/D.md) | Colorful Bracket Sequence | スタックで、最後に開いたかっことくらべる | [D.py](ABC394/D.py) |
| [ABC394 E](ABC394/E.md) | Palindromic Shortest Path | 真ん中から、両側に同じ文字を足す | [E.py](ABC394/E.py) |
| [ABC394 F](ABC394/F.md) | Alkane | 次数 4 の頂点を、子から 3 つ選ぶ木の DP | [F.py](ABC394/F.py) |
| [ABC394 G](ABC394/G.md) | Dense Buildings | 通れる一番高い階を、つなぐ順番の木で調べる | [G.py](ABC394/G.py) |
| [ABC395 A](ABC395/A.md) | Strictly Increasing? | となりより大きいか | [A.py](ABC395/A.py) |
| [ABC395 B](ABC395/B.md) | Make Target | はしからの距離で決まる | [B.py](ABC395/B.py) |
| [ABC395 C](ABC395/C.md) | Shortest Duplicate Subarray | 同じ値の、直前との間隔の最小 | [C.py](ABC395/C.py) |
| [ABC395 D](ABC395/D.md) | Pigeon Swap | 巣に名札を付けて、名札だけを入れかえる | [D.py](ABC395/D.py) |
| [ABC395 E](ABC395/E.md) | Flip Edge | 辺が逆向きかどうかも、頂点に入れる | [E.py](ABC395/E.py) |
| [ABC395 F](ABC395/F.md) | Smooth Occlusion | 削った後の上の歯の、上限をなだらかにする | [F.py](ABC395/F.py) |
| [ABC395 G](ABC395/G.md) | Minimum Steiner Tree 2 | 決まった K 点のシュタイナー木を、先に計算 | [G.py](ABC395/G.py) |
| [ABC396 A](ABC396/A.md) | Triple Four | 3つ続けて同じか | [A.py](ABC396/A.py) |
| [ABC396 B](ABC396/B.md) | Card Pile | スタック | [B.py](ABC396/B.py) |
| [ABC396 C](ABC396/C.md) | Buy Balls | 大きい順に取って、白は黒の数まで | [C.py](ABC396/C.py) |
| [ABC396 D](ABC396/D.md) | Minimum XOR Path | 10 頂点なので、全部の道を試す | [D.py](ABC396/D.py) |
| [ABC396 E](ABC396/E.md) | Min of Restricted Sum | つながった部分ごとに、ビットごとに選ぶ | [E.py](ABC396/E.py) |
| [ABC396 F](ABC396/F.md) | Rotated Inversions | 一番大きい値が 0 にもどるときだけ変わる | [F.py](ABC396/F.py) |
| [ABC396 G](ABC396/G.md) | Flip Row or Col | 列の反転を決めると、行は小さい方を選ぶだけ | [G.py](ABC396/G.py) |
| [ABC397 A](ABC397/A.md) | Thermometer | 体温の区切り | [A.py](ABC397/A.py) |
| [ABC397 B](ABC397/B.md) | Ticket Gate Log | 次に来るべき文字とくらべる | [B.py](ABC397/B.py) |
| [ABC397 C](ABC397/C.md) | Variety Split Easy | 左から、右からの種類数を先に求める | [C.py](ABC397/C.py) |
| [ABC397 D](ABC397/D.md) | Cubes | 差を決めると、二次方程式になる | [D.py](ABC397/D.py) |
| [ABC397 E](ABC397/E.md) | Path Decomposition of a Tree | 下から順に、長さ K の道を切り取る | [E.py](ABC397/E.py) |
| [ABC397 F](ABC397/F.md) | Variety Split Hard | 2つ目の区切りを動かし、1つ目の区切りの点数を区間に足す | [F.py](ABC397/F.py) |
| [ABC397 G](ABC397/G.md) | Maximize Distance | 距離を d にするのに必要な辺の数は、最小カット | [G.py](ABC397/G.py) |
| [ABC398 A](ABC398/A.md) | Doors in the Center | 真ん中に = を置く | [A.py](ABC398/A.py) |
| [ABC398 B](ABC398/B.md) | Full House 3 | 枚数の多い順に2種類 | [B.py](ABC398/B.py) |
| [ABC398 C](ABC398/C.md) | Uniqueness | 1人だけが持つ数の最大 | [C.py](ABC398/C.py) |
| [ABC398 D](ABC398/D.md) | Bonfire | 煙ではなく、たき火と人を動かす | [D.py](ABC398/D.py) |
| [ABC398 E](ABC398/E.md) | Tree Game | 加えられる辺の数は、最初から決まっている | [E.py](ABC398/E.py) |
| [ABC398 F](ABC398/F.md) | ABCBA | 後ろに付いている、一番長い回文を探す | [F.py](ABC398/F.py) |
| [ABC398 G](ABC398/G.md) | Not Only Tree Game | 奇数の部分があるかどうかと、偶奇で決まる | [G.py](ABC398/G.py) |
| [ABC399 A](ABC399/A.md) | Hamming Distance | 違う場所を数える | [A.py](ABC399/A.py) |
| [ABC399 B](ABC399/B.md) | Ranking with Ties | 自分より上の人数 + 1 | [B.py](ABC399/B.py) |
| [ABC399 C](ABC399/C.md) | Make it Forest | UnionFind で、いらない辺を数える | [C.py](ABC399/C.py) |
| [ABC399 D](ABC399/D.md) | Switch Seats | 1つ目同士、2つ目同士が隣にいる | [D.py](ABC399/D.py) |
| [ABC399 E](ABC399/E.md) | Replace | 文字の変わり方を矢印にして、輪を数える | [E.py](ABC399/E.py) |
| [ABC399 F](ABC399/F.md) | Range Power Sum | 累積和の差の K 乗を、二項定理で開く | [F.py](ABC399/F.py) |
| [ABC399 G](ABC399/G.md) | Colorful Spanning Tree | 色の区間をしゃくとりで動かし、マトロイド交差を直していく | [G.py](ABC399/G.py) |
| [ABC400 A](ABC400/A.md) | ABC400 Party | 400 の約数か | [A.py](ABC400/A.py) |
| [ABC400 B](ABC400/B.md) | Sum of Geometric Series | 大きくなったら止める | [B.py](ABC400/B.py) |
| [ABC400 C](ABC400/C.md) | 2^a b^2 | 2 の指数の偶奇で分ける | [C.py](ABC400/C.py) |
| [ABC400 D](ABC400/D.md) | Takahashi the Wall Breaker | 歩くのは 0、前蹴りは 1 の最短経路 | [D.py](ABC400/D.py) |
| [ABC400 E](ABC400/E.md) | Ringo's Favorite Numbers 3 | 平方根を取ると、素因数が2種類の数 | [E.py](ABC400/E.py) |
| [ABC400 F](ABC400/F.md) | Happy Birthday! 3 | 同じ色でつながる操作をまとめる、区間の DP | [F.py](ABC400/F.py) |
| [ABC400 G](ABC400/G.md) | Patisserie ABC 3 | 組にしないで、1個ずつ項目を選ぶ。値段を付けて個数を合わせる | [G.py](ABC400/G.py) |

## ABC401～410

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC401 A](ABC401/A.md) | Status Code | 百の位を見る | [A.py](ABC401/A.py) |
| [ABC401 B](ABC401/B.md) | Unauthorized | ログイン中かを持つ | [B.py](ABC401/B.py) |
| [ABC401 C](ABC401/C.md) | K-bonacci | 直前の K 個の合計を持ち続ける | [C.py](ABC401/C.py) |
| [ABC401 D](ABC401/D.md) | Logical Filling | 置ける最大の個数とくらべる | [D.py](ABC401/D.py) |
| [ABC401 E](ABC401/E.md) | Reachable Set | 頂点を順に加えて、外側の隣の数を数える | [E.py](ABC401/E.py) |
| [ABC401 F](ABC401/F.md) | Add One Edge 3 | つなぐ辺を通る場合と、通らない場合 | [F.py](ABC401/F.py) |
| [ABC401 G](ABC401/G.md) | Push Simultaneously | 一番長い移動を、二分探索で小さくする | [G.py](ABC401/G.py) |
| [ABC402 A](ABC402/A.md) | CBC | 大文字だけ残す | [A.py](ABC402/A.py) |
| [ABC402 B](ABC402/B.md) | Restaurant Queue | キュー | [B.py](ABC402/B.py) |
| [ABC402 C](ABC402/C.md) | Dislike Foods | 食材から料理へ、残りの数を減らす | [C.py](ABC402/C.py) |
| [ABC402 D](ABC402/D.md) | Line Crossing | 平行な直線は、番号の和が同じ | [D.py](ABC402/D.py) |
| [ABC402 E](ABC402/E.md) | Payment Required | 残りのお金と、解けていない問題の集合 | [E.py](ABC402/E.py) |
| [ABC402 F](ABC402/F.md) | Path to Integer | 真ん中の対角線で、前半と後半に分ける | [F.py](ABC402/F.py) |
| [ABC402 G](ABC402/G.md) | Sum of Prod of Mod of Linear | 積を2乗の和に直して、床関数の和で求める | [G.py](ABC402/G.py) |
| [ABC403 A](ABC403/A.md) | Odd Position Sum | 1つおきに足す | [A.py](ABC403/A.py) |
| [ABC403 B](ABC403/B.md) | Four Hidden | 重ねる場所を全部試す | [B.py](ABC403/B.py) |
| [ABC403 C](ABC403/C.md) | 403 Forbidden | 全部見られる人には印を付ける | [C.py](ABC403/C.py) |
| [ABC403 D](ABC403/D.md) | Forbidden Difference | D ずつ離れた列ごとに、DP で残す | [D.py](ABC403/D.py) |
| [ABC403 E](ABC403/E.md) | Forbidden Prefix | トライ木の頂点に、数えている個数を持つ | [E.py](ABC403/E.py) |
| [ABC403 F](ABC403/F.md) | Shortest One Formula | 足し算・掛け算・かっこの形ごとに、一番短い式を求める | [F.py](ABC403/F.py) |
| [ABC403 G](ABC403/G.md) | Odd Position Sum Query | 奇数番目と偶数番目の合計を、セグメント木でつなぐ | [G.py](ABC403/G.py) |
| [ABC404 A](ABC404/A.md) | Not Found | ない文字を1つ | [A.py](ABC404/A.py) |
| [ABC404 B](ABC404/B.md) | Grid Rotation | 4つの向きを試す | [B.py](ABC404/B.py) |
| [ABC404 C](ABC404/C.md) | Cycle Graph? | 全部の次数が 2 で、1つにつながっている | [C.py](ABC404/C.py) |
| [ABC404 D](ABC404/D.md) | Goin' to the Zoo | 1つの動物園に行くのは、0回・1回・2回 | [D.py](ABC404/D.py) |
| [ABC404 E](ABC404/E.md) | Bowls and Beans | 右から運び、止まらないといけない時だけ止まる | [E.py](ABC404/E.py) |
| [ABC404 F](ABC404/F.md) | Lost and Pound | ボタンごとの「うれしさ」を、押す回数で分ける | [F.py](ABC404/F.py) |
| [ABC404 G](ABC404/G.md) | Specified Range Sums | 累積和の差の条件を、一番長い道に直す | [G.py](ABC404/G.py) |
| [ABC405 A](ABC405/A.md) | Is it rated? | Div ごとの範囲 | [A.py](ABC405/A.py) |
| [ABC405 B](ABC405/B.md) | Not All | 書かれた通りに後ろから消す | [B.py](ABC405/B.py) |
| [ABC405 C](ABC405/C.md) | Sum of Product | 全体の2乗から、自分同士を引く | [C.py](ABC405/C.py) |
| [ABC405 D](ABC405/D.md) | Escape Route | 非常口から逆に広げて、来た向きを書く | [D.py](ABC405/D.py) |
| [ABC405 E](ABC405/E.md) | Fruit Lineup | 最後のリンゴより左にあるオレンジの数で分ける | [E.py](ABC405/E.py) |
| [ABC405 F](ABC405/F.md) | Chord Crossing | かこまれている深さの、区間の最小 | [F.py](ABC405/F.py) |
| [ABC405 G](ABC405/G.md) | Range Shuffle Query | Mo の方法と、値の平方分割 | [G.py](ABC405/G.py) |
| [ABC406 A](ABC406/A.md) | Not Acceptable | 時刻を組でくらべる | [A.py](ABC406/A.py) |
| [ABC406 B](ABC406/B.md) | Product Calculator | 桁があふれたら 1 にもどる | [B.py](ABC406/B.py) |
| [ABC406 C](ABC406/C.md) | ~ | 上がる・下がるの、続く長さにまとめる | [C.py](ABC406/C.py) |
| [ABC406 D](ABC406/D.md) | Garbage Removal | 行ごと・列ごとのリストと、「もうない」の印 | [D.py](ABC406/D.py) |
| [ABC406 E](ABC406/E.md) | Popcount Sum 3 | 上の桁から見て、個数と合計を数える | [E.py](ABC406/E.py) |
| [ABC406 F](ABC406/F.md) | Compare Tree Weights | 部分木は、オイラーツアーの区間 | [F.py](ABC406/F.py) |
| [ABC406 G](ABC406/G.md) | Travelling Salesman Problem | 折れ線の傾きの変わり目を持つ（slope trick） | [G.py](ABC406/G.py) |
| [ABC407 A](ABC407/A.md) | Approximation | 整数だけで四捨五入 | [A.py](ABC407/A.py) |
| [ABC407 B](ABC407/B.md) | P(X or Y) | 36 通りを全部調べる | [B.py](ABC407/B.py) |
| [ABC407 C](ABC407/C.md) | Security 2 | 後ろの桁から、B を押す回数が決まる | [C.py](ABC407/C.py) |
| [ABC407 D](ABC407/D.md) | Domino Covering XOR | ドミノの置き方を全部試す | [D.py](ABC407/D.py) |
| [ABC407 E](ABC407/E.md) | Most Valuable Parentheses | 前から順に、使えるものの中で一番大きいものを取る | [E.py](ABC407/E.py) |
| [ABC407 F](ABC407/F.md) | Sums of Sliding Window Maximum | 数ごとに、最大になる区間の個数を長さ別に足す | [F.py](ABC407/F.py) |
| [ABC407 G](ABC407/G.md) | Domino Covering SUM | 市松模様に分けて、重み付きの二部マッチング | [G.py](ABC407/G.py) |
| [ABC408 A](ABC408/A.md) | Timeout | 間かくが S 以下か | [A.py](ABC408/A.py) |
| [ABC408 B](ABC408/B.md) | Compression | 重なりを除いて並べる | [B.py](ABC408/B.py) |
| [ABC408 C](ABC408/C.md) | Not All Covered | 一番手うすな城壁を探す | [C.py](ABC408/C.py) |
| [ABC408 D](ABC408/D.md) | Flip to Gather | 残す区間の「得」を最大にする | [D.py](ABC408/D.py) |
| [ABC408 E](ABC408/E.md) | Minimum OR Path | 上の桁から、使わなくて済むか試す | [E.py](ABC408/E.py) |
| [ABC408 F](ABC408/F.md) | Athletic | 低い足場から順に、範囲の最大を使う | [F.py](ABC408/F.py) |
| [ABC408 G](ABC408/G.md) | A/B < p/q < C/D | 整数部分を引いて、逆数にする（連分数） | [G.py](ABC408/G.py) |
| [ABC409 A](ABC409/A.md) | Conflict | 同じ場所が両方 o か | [A.py](ABC409/A.py) |
| [ABC409 B](ABC409/B.md) | Citation | x を全部試す | [B.py](ABC409/B.py) |
| [ABC409 C](ABC409/C.md) | Equilateral Triangle | 円周の3分の1ずつ離れた場所の個数を掛ける | [C.py](ABC409/C.py) |
| [ABC409 D](ABC409/D.md) | String Rotation | 初めて下がる所の文字を、後ろへ移す | [D.py](ABC409/D.py) |
| [ABC409 E](ABC409/E.md) | Pair Annihilation | 辺ごとに、必ず通る個数を考える | [E.py](ABC409/E.py) |
| [ABC409 F](ABC409/F.md) | Connecting Points | つながった部分同士の距離の表を持つ | [F.py](ABC409/F.py) |
| [ABC409 G](ABC409/G.md) | Accumulation of Wealth | 生まれた時刻ごとに、増える割合を掛ける | [G.py](ABC409/G.py) |
| [ABC410 A](ABC410/A.md) | G1 | 出られるレースを数える | [A.py](ABC410/A.py) |
| [ABC410 B](ABC410/B.md) | Reverse Proxy | 一番少ない箱を探す | [B.py](ABC410/B.py) |
| [ABC410 C](ABC410/C.md) | Rotatable Array | 列は動かさず、先頭の場所だけを動かす | [C.py](ABC410/C.py) |
| [ABC410 D](ABC410/D.md) | XOR Shortest Walk | 「頂点と、今までの XOR」を1つの場所と考える | [D.py](ABC410/D.py) |
| [ABC410 E](ABC410/E.md) | Battles in a Row | 残りの体力ごとに、残せる魔力の最大を持つ | [E.py](ABC410/E.py) |
| [ABC410 F](ABC410/F.md) | Balanced Rectangles | 短い方の辺で2本の線を選び、累積和の同じ値を数える | [F.py](ABC410/F.py) |
| [ABC410 G](ABC410/G.md) | Longest Chord Chain | 円を切り開いて、入れ子の一番長い列を求める | [G.py](ABC410/G.py) |

## ABC411～420

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC411 A](ABC411/A.md) | Required Length | 長さをくらべる | [A.py](ABC411/A.py) |
| [ABC411 B](ABC411/B.md) | Distance Table | 1つずつ足していく | [B.py](ABC411/B.py) |
| [ABC411 C](ABC411/C.md) | Black Intervals | 隣が黒かどうかで、区間の数が変わる | [C.py](ABC411/C.py) |
| [ABC411 D](ABC411/D.md) | Conflict 2 | 文字列を写さず、「どの続きか」だけを覚える | [D.py](ABC411/D.py) |
| [ABC411 E](ABC411/E.md) | E [max] | 値の小さい順に、確率の積を直していく | [E.py](ABC411/E.py) |
| [ABC411 F](ABC411/F.md) | Contraction | 隣の集合を、小さい方から大きい方へまとめる | [F.py](ABC411/F.py) |
| [ABC411 G](ABC411/G.md) | Count Cycles | 通った頂点の集合と、今いる頂点の DP | [G.py](ABC411/G.py) |
| [ABC412 A](ABC412/A.md) | Task Failed Successfully | 目標をこえた日 | [A.py](ABC412/A.py) |
| [ABC412 B](ABC412/B.md) | Precondition | 大文字の前の文字を調べる | [B.py](ABC412/B.py) |
| [ABC412 C](ABC412/C.md) | Giant Domino | 倒せる中で、一番大きいドミノを選ぶ | [C.py](ABC412/C.py) |
| [ABC412 D](ABC412/D.md) | Make 2-Regular Graph | 全部の次数が 2 のグラフを、全部作ってくらべる | [D.py](ABC412/D.py) |
| [ABC412 E](ABC412/E.md) | LCM Sequence | 素数の何乗かになっている数で、最小公倍数が変わる | [E.py](ABC412/E.py) |
| [ABC412 F](ABC412/F.md) | Socks 4 | 枚数の多い色から順に、期待値を求める | [F.py](ABC412/F.py) |
| [ABC412 G](ABC412/G.md) | Degree Harmony | 頂点を A_i 個に分けて、完全マッチングの重みを行列式で求める | [G.py](ABC412/G.py) |
| [ABC413 A](ABC413/A.md) | Content Too Large | 合計とくらべる | [A.py](ABC413/A.py) |
| [ABC413 B](ABC413/B.md) | cat 2 | つなげた結果を集合に入れる | [B.py](ABC413/B.py) |
| [ABC413 C](ABC413/C.md) | Large Queue | 「同じ数が何個」のまとまりで持つ | [C.py](ABC413/C.py) |
| [ABC413 D](ABC413/D.md) | Make Geometric Sequence | 絶対値の小さい順に並べて確かめる | [D.py](ABC413/D.py) |
| [ABC413 E](ABC413/E.md) | Reverse 2^i | 小さいかたまりから、左右の入れかえを決める | [E.py](ABC413/E.py) |
| [ABC413 F](ABC413/F.md) | No Passage | 2番目に近い隣が決まったら、そのマスも決まる | [F.py](ABC413/F.py) |
| [ABC413 G](ABC413/G.md) | Big Banned Grid | 障害物が、辺から辺までつながっているか | [G.py](ABC413/G.py) |
| [ABC414 A](ABC414/A.md) | Streamer Takahashi | 範囲に全部入るか | [A.py](ABC414/A.py) |
| [ABC414 B](ABC414/B.md) | String Too Long | 作る前に長さを調べる | [B.py](ABC414/B.py) |
| [ABC414 C](ABC414/C.md) | Palindromic in Both Bases | 十進法の回文を全部作って、確かめる | [C.py](ABC414/C.py) |
| [ABC414 D](ABC414/D.md) | Transmission Mission | 大きいすき間から順に、つながないことにする | [D.py](ABC414/D.py) |
| [ABC414 E](ABC414/E.md) | Count A%B=C | b を決めて、割り切れない a を数える | [E.py](ABC414/E.py) |
| [ABC414 F](ABC414/F.md) | Jump Traveling | 頂点と残りの歩数ごとに、来た向きを2つまで覚える | [F.py](ABC414/F.py) |
| [ABC414 G](ABC414/G.md) | AtCoder Express 4 | セグメント木を頂点にした、ダイクストラ法 | [G.py](ABC414/G.py) |
| [ABC415 A](ABC415/A.md) | Unsupported Type | 含まれるか | [A.py](ABC415/A.py) |
| [ABC415 B](ABC415/B.md) | Pick Two | 場所を集めて2つずつ | [B.py](ABC415/B.py) |
| [ABC415 C](ABC415/C.md) | Mixture | 作れる状態を、小さい番号から順に広げる | [C.py](ABC415/C.py) |
| [ABC415 D](ABC415/D.md) | Get Many Stickers | 減る本数が少ない交換から使う | [D.py](ABC415/D.py) |
| [ABC415 E](ABC415/E.md) | Hungry Takahashi | ゴールから逆に、必要な枚数を求める | [E.py](ABC415/E.py) |
| [ABC415 F](ABC415/F.md) | Max Combo | 左はし・右はし・全体の、続く長さを持つセグメント木 | [F.py](ABC415/F.py) |
| [ABC415 G](ABC415/G.md) | Get Many Cola | 多いうちは一番得な交換、少なくなったら DP | [G.py](ABC415/G.py) |
| [ABC416 A](ABC416/A.md) | Vacation Validation | 切り取って調べる | [A.py](ABC416/A.py) |
| [ABC416 B](ABC416/B.md) | 1D Akari | 区間ごとに1つ置く | [B.py](ABC416/B.py) |
| [ABC416 C](ABC416/C.md) | Concat (X-th) | 全部作って並べる | [C.py](ABC416/C.py) |
| [ABC416 D](ABC416/D.md) | Match, Mod, Minimize 2 | 余りを取るときに引かれる回数を最大にする | [D.py](ABC416/D.py) |
| [ABC416 E](ABC416/E.md) | Development | 空港の頂点を1つ作り、辺が増えるたびに表を直す | [E.py](ABC416/E.py) |
| [ABC416 F](ABC416/F.md) | Paint Tree 2 | 頂点が道のどこにあるかを状態にする、木の DP | [F.py](ABC416/F.py) |
| [ABC416 G](ABC416/G.md) | Concat (1st) | 後ろから作り、ずらした自分自身と比べる | [G.py](ABC416/G.py) |
| [ABC417 A](ABC417/A.md) | A Substring | 両はしを取り除く | [A.py](ABC417/A.py) |
| [ABC417 B](ABC417/B.md) | Search and Delete | あれば1つ消す | [B.py](ABC417/B.py) |
| [ABC417 C](ABC417/C.md) | Distance Indicators | 式を移項して、i だけの値と j だけの値に分ける | [C.py](ABC417/C.py) |
| [ABC417 D](ABC417/D.md) | Takahashi's Expectation | 小さいテンションの答えを、後ろから表にする | [D.py](ABC417/D.py) |
| [ABC417 E](ABC417/E.md) | A Path in A Dictionary | 番号の小さい頂点から進む、深さ優先探索 | [E.py](ABC417/E.py) |
| [ABC417 F](ABC417/F.md) | Random Gathering | 同じ値が続く区間をまとめて持つ | [F.py](ABC417/F.py) |
| [ABC417 G](ABC417/G.md) | Binary Cat | 重い方の子へ、まとめて飛ぶ | [G.py](ABC417/G.py) |
| [ABC418 A](ABC418/A.md) | I'm a teapot | tea で終わるか | [A.py](ABC418/A.py) |
| [ABC418 B](ABC418/B.md) | You're a teapot | 部分文字列を全部調べる | [B.py](ABC418/B.py) |
| [ABC418 C](ABC418/C.md) | Flush | どの味も B − 1 個までだったら負ける | [C.py](ABC418/C.py) |
| [ABC418 D](ABC418/D.md) | XNOR Operation | 0 の個数の偶奇だけで決まる | [D.py](ABC418/D.py) |
| [ABC418 E](ABC418/E.md) | Trapezium | 平行な組を数え、平行四辺形を1回引く | [E.py](ABC418/E.py) |
| [ABC418 F](ABC418/F.md) | We're teapots | 個数が決まっている場所ごとに切って、行列をセグメント木に置く | [F.py](ABC418/F.py) |
| [ABC418 G](ABC418/G.md) | Binary Operation | 小さい例から、決まりを自動で作る | [G.py](ABC418/G.py) |
| [ABC419 A](ABC419/A.md) | AtCoder Language | 辞書にない単語 | [A.py](ABC419/A.py) |
| [ABC419 B](ABC419/B.md) | Get Min | 最小を取り出す | [B.py](ABC419/B.py) |
| [ABC419 C](ABC419/C.md) | King's Summit | 縦と横の、一番離れた2人だけで決まる | [C.py](ABC419/C.py) |
| [ABC419 D](ABC419/D.md) | Substr Swap | 入れかえた回数の偶奇だけを数える | [D.py](ABC419/D.py) |
| [ABC419 E](ABC419/E.md) | Subarray Sum Divisibility | 最初の L 個の値を決めれば、残りは決まる | [E.py](ABC419/E.py) |
| [ABC419 F](ABC419/F.md) | All Included | 文字列を探す機械と、見つけた集合の DP | [F.py](ABC419/F.py) |
| [ABC419 G](ABC419/G.md) | Count Simple Paths 2 | 枝と一本道をまとめて、小さいグラフで全部試す | [G.py](ABC419/G.py) |
| [ABC420 A](ABC420/A.md) | What month is it? | 12 で割った余り | [A.py](ABC420/A.py) |
| [ABC420 B](ABC420/B.md) | Most Minority | 投票ごとに少ない方へ点を入れる | [B.py](ABC420/B.py) |
| [ABC420 C](ABC420/C.md) | Sum of Min Query | 変わった場所の分だけ直す | [C.py](ABC420/C.py) |
| [ABC420 D](ABC420/D.md) | Toggle Maze | 「場所と、ドアの状態」で幅優先探索 | [D.py](ABC420/D.py) |
| [ABC420 E](ABC420/E.md) | Reachability Query | つながった部分ごとに、黒の個数を持つ | [E.py](ABC420/E.py) |
| [ABC420 F](ABC420/F.md) | kirinuki | 高さの山をスタックでたどり、個数は表から引く | [F.py](ABC420/F.py) |
| [ABC420 G](ABC420/G.md) | sqrt(n²+n+X) | 2乗の差を、掛け算に直す | [G.py](ABC420/G.py) |

## ABC421～430

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC421 A](ABC421/A.md) | Misdelivery | 部屋の人の名前 | [A.py](ABC421/A.py) |
| [ABC421 B](ABC421/B.md) | Fibonacci Reversed | 足して逆にする | [B.py](ABC421/B.py) |
| [ABC421 C](ABC421/C.md) | Alternated | A を偶数番目か奇数番目に集める | [C.py](ABC421/C.py) |
| [ABC421 D](ABC421/D.md) | RLE Moving | 相手から見た位置と速さで考える | [D.py](ABC421/D.py) |
| [ABC421 E](ABC421/E.md) | Yacht | 後ろから、一番よいキープの期待値を求める | [E.py](ABC421/E.py) |
| [ABC421 F](ABC421/F.md) | Erase between X and Y | 両方の向きに、同時に探す | [F.py](ABC421/F.py) |
| [ABC421 G](ABC421/G.md) | Increase to make it Increasing | 隣との差を、最小費用流で直す | [G.py](ABC421/G.py) |
| [ABC422 A](ABC422/A.md) | Stage Clear | 8 の次は次のワールド | [A.py](ABC422/A.py) |
| [ABC422 B](ABC422/B.md) | Looped Rope | となりの黒を数える | [B.py](ABC422/B.py) |
| [ABC422 C](ABC422/C.md) | AtCoder AAC Contest | 3つの上限の最小 | [C.py](ABC422/C.py) |
| [ABC422 D](ABC422/D.md) | Least Unbalanced | 半分ずつに分けると、差は 1 以下 | [D.py](ABC422/D.py) |
| [ABC422 E](ABC422/E.md) | Colinear | でたらめに2点を選べば、4分の1で当たる | [E.py](ABC422/E.py) |
| [ABC422 F](ABC422/F.md) | Eat and Ride | 残りの辺の数を決めておく | [F.py](ABC422/F.py) |
| [ABC422 G](ABC422/G.md) | Balls and Boxes | 区別しないなら足し算の DP、区別するならたたみ込み | [G.py](ABC422/G.py) |
| [ABC423 A](ABC423/A.md) | Scary Fee | 1000 円ごとに 1000 + C 円 | [A.py](ABC423/A.py) |
| [ABC423 B](ABC423/B.md) | Locked Rooms | 最初と最後の閉まったドア | [B.py](ABC423/B.py) |
| [ABC423 C](ABC423/C.md) | Lock All Doors | 一番遠い開いたドアまで行って、もどりながら閉める | [C.py](ABC423/C.py) |
| [ABC423 D](ABC423/D.md) | Long Waiting | 帰る時刻の早い順に、席を空ける | [D.py](ABC423/D.py) |
| [ABC423 E](ABC423/E.md) | Sum of Subarrays | 数ごとに、何回足されるかを数える | [E.py](ABC423/E.py) |
| [ABC423 F](ABC423/F.md) | Loud Cicada | 「ちょうど M 種類」の包除原理 | [F.py](ABC423/F.py) |
| [ABC423 G](ABC423/G.md) | Small Multiple 2 | 付け足す桁数を増やしながら、前と後ろに分ける | [G.py](ABC423/G.py) |
| [ABC424 A](ABC424/A.md) | Isosceles | 2つの辺が同じか | [A.py](ABC424/A.py) |
| [ABC424 B](ABC424/B.md) | Perfect | 解いた数が M になったとき | [B.py](ABC424/B.py) |
| [ABC424 C](ABC424/C.md) | New Skill Acquired | 習得したスキルから、次に習得できるスキルへ | [C.py](ABC424/C.py) |
| [ABC424 D](ABC424/D.md) | 2x2 Erasing 2 | 1行上の形だけを覚える | [D.py](ABC424/D.py) |
| [ABC424 E](ABC424/E.md) | Cut in Half | 同じ長さの棒をまとめて半分にする | [E.py](ABC424/E.py) |
| [ABC424 F](ABC424/F.md) | Adding Chords | でたらめな数の XOR で、交わりを調べる | [F.py](ABC424/F.py) |
| [ABC424 G](ABC424/G.md) | Set list | 人数の多い曲から順に選ぶナップサック | [G.py](ABC424/G.py) |
| [ABC425 A](ABC425/A.md) | Sigma Cubes | 符号を入れかえて足す | [A.py](ABC425/A.py) |
| [ABC425 B](ABC425/B.md) | Find Permutation 2 | 残りの数で埋める | [B.py](ABC425/B.py) |
| [ABC425 C](ABC425/C.md) | Rotate and Sum Query | 先頭の場所をずらし、累積和は2周分 | [C.py](ABC425/C.py) |
| [ABC425 D](ABC425/D.md) | Ulam-Warburton Automaton | 新しく黒くなったマスの隣だけを見る | [D.py](ABC425/D.py) |
| [ABC425 E](ABC425/E.md) | Count Sequences 2 | 割り算のできない余りは、パスカルの三角形 | [E.py](ABC425/E.py) |
| [ABC425 F](ABC425/F.md) | Inserting Process | 続く同じ文字は、1つだけを代表にする | [F.py](ABC425/F.py) |
| [ABC425 G](ABC425/G.md) | Sum of Min of XOR | トライ木の部分ごとに、全部の x の合計を求めておく | [G.py](ABC425/G.py) |
| [ABC426 A](ABC426/A.md) | OS Versions | 順番を番号にする | [A.py](ABC426/A.py) |
| [ABC426 B](ABC426/B.md) | The Odd One Out | 1回だけ出る文字 | [B.py](ABC426/B.py) |
| [ABC426 C](ABC426/C.md) | Upgrade Required | 古いバージョンは、一度なくなれば終わり | [C.py](ABC426/C.py) |
| [ABC426 D](ABC426/D.md) | Pop and Insert | 残すかたまりを1つ決める | [D.py](ABC426/D.py) |
| [ABC426 E](ABC426/E.md) | Closest Moment | 相手から見た動きは、点と線分の距離 | [E.py](ABC426/E.py) |
| [ABC426 F](ABC426/F.md) | Clearance | 商品ごとに、売り切れる注文を先に求める | [F.py](ABC426/F.py) |
| [ABC426 G](ABC426/G.md) | Range Knapsack Query | 真ん中で分けて、左右のナップサックを合わせる | [G.py](ABC426/G.py) |
| [ABC427 A](ABC427/A.md) | ABC -> AC | 真ん中を飛ばしてつなぐ | [A.py](ABC427/A.py) |
| [ABC427 B](ABC427/B.md) | Sum of Digits Sequence | 前から順に求める | [B.py](ABC427/B.py) |
| [ABC427 C](ABC427/C.md) | Bipartize | 2色の塗り方を全部試す | [C.py](ABC427/C.py) |
| [ABC427 D](ABC427/D.md) | The Simple Game | 最後から逆に、勝ち負けを決める | [D.py](ABC427/D.py) |
| [ABC427 E](ABC427/E.md) | Wind Cleaning | ゴミではなく、自分とマス目を動かす | [E.py](ABC427/E.py) |
| [ABC427 F](ABC427/F.md) | Not Adjacent | 前半と後半に分け、つなぎ目だけ気をつける | [F.py](ABC427/F.py) |
| [ABC427 G](ABC427/G.md) | Takahashi's Expectation 2 | がっかりする回数の、境目だけを持つ | [G.py](ABC427/G.py) |
| [ABC428 A](ABC428/A.md) | Grandma's Footsteps | 周期に分ける | [A.py](ABC428/A.py) |
| [ABC428 B](ABC428/B.md) | Most Frequent Substrings | 部分文字列を数えて並べる | [B.py](ABC428/B.py) |
| [ABC428 C](ABC428/C.md) | Brackets Stack Query | 深さと、今までの深さの最小を積む | [C.py](ABC428/C.py) |
| [ABC428 D](ABC428/D.md) | 183184 | 桁数ごとに、平方数の個数を平方根で数える | [D.py](ABC428/D.py) |
| [ABC428 E](ABC428/E.md) | Farthest Vertex | 一番遠いのは、直径の両はしのどちらか | [E.py](ABC428/E.py) |
| [ABC428 F](ABC428/F.md) | Pyramid Alignment | 同じ方にそろったかたまりを、スタックに積む | [F.py](ABC428/F.py) |
| [ABC428 G](ABC428/G.md) | Necklace | バーンサイドの定理と、かけ算の世界の log | [G.py](ABC428/G.py) |
| [ABC429 A](ABC429/A.md) | Too Many Requests | i と M をくらべる | [A.py](ABC429/A.py) |
| [ABC429 B](ABC429/B.md) | N - 1 | 取り除く数は決まっている | [B.py](ABC429/B.py) |
| [ABC429 C](ABC429/C.md) | Odd One Subsequence | 同じ値の2つと、違う1つ | [C.py](ABC429/C.py) |
| [ABC429 D](ABC429/D.md) | On AtCoder Conference | 次に会う人が同じ出発点をまとめる | [D.py](ABC429/D.py) |
| [ABC429 E](ABC429/E.md) | Hit and Away | 近い安全な頂点を、2つまで覚える幅優先探索 | [E.py](ABC429/E.py) |
| [ABC429 F](ABC429/F.md) | Shortest Path Query | 3行の迷路は、もどらなくてよい | [F.py](ABC429/F.py) |
| [ABC429 G](ABC429/G.md) | Sum of Pow of Mod of Linear | 回る動きを、小さい範囲にまとめていく | [G.py](ABC429/G.py) |
| [ABC430 A](ABC430/A.md) | Candy Cookie Law | 違反するのはどんなときか | [A.py](ABC430/A.py) |
| [ABC430 B](ABC430/B.md) | Count Subgrid | 切り取って集合に入れる | [B.py](ABC430/B.py) |
| [ABC430 C](ABC430/C.md) | Truck Driver | 左はしごとに、右はしの範囲を求める | [C.py](ABC430/C.py) |
| [ABC430 D](ABC430/D.md) | Neighbor Distance | 逆から見て、連結リストから人を取り除く | [D.py](ABC430/D.py) |
| [ABC430 E](ABC430/E.md) | Shift String | A を2周分ならべて、B を探す | [E.py](ABC430/E.py) |
| [ABC430 F](ABC430/F.md) | Back and Forth Filling | 必ず左にある数と、必ず右にある数を数える | [F.py](ABC430/F.py) |
| [ABC430 G](ABC430/G.md) | Range Set Modifying Query | 要素ごとに「入っている区間」の切れ目を持つ | [G.py](ABC430/G.py) |

## ABC431～440

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC431 A](ABC431/A.md) | Robot Balance | 足りない分 | [A.py](ABC431/A.py) |
| [ABC431 B](ABC431/B.md) | Robot Weight | 付いているかの印 | [B.py](ABC431/B.py) |
| [ABC431 C](ABC431/C.md) | Robot Factory | 軽い頭 K 個と、重い体 K 個 | [C.py](ABC431/C.py) |
| [ABC431 D](ABC431/D.md) | Robot Customize | 頭の重さを決めるナップサック | [D.py](ABC431/D.py) |
| [ABC431 E](ABC431/E.md) | Reflection on Grid | 光の向きも状態にした、重さ 0 と 1 の最短経路 | [E.py](ABC431/E.py) |
| [ABC431 F](ABC431/F.md) | Almost Sorted 2 | 小さい順に入れて、入れる場所を数える | [F.py](ABC431/F.py) |
| [ABC431 G](ABC431/G.md) | One Time Swap 2 | 小さくなる交換、同じ、大きくなる交換に分ける | [G.py](ABC431/G.py) |
| [ABC432 A](ABC432/A.md) | Permute to Maximize | 大きい順に並べる | [A.py](ABC432/A.py) |
| [ABC432 B](ABC432/B.md) | Permute to Minimize | 0 以外の最小を先頭に | [B.py](ABC432/B.py) |
| [ABC432 C](ABC432/C.md) | Candy Tribulation | 一番飴の少ない子に、全部大きい飴を配る | [C.py](ABC432/C.py) |
| [ABC432 D](ABC432/D.md) | Suddenly, A Tempest | 長方形を切り分けて動かす | [D.py](ABC432/D.py) |
| [ABC432 E](ABC432/E.md) | Clamp | l 以下、間、r 以上に分けて BIT で数える | [E.py](ABC432/E.py) |
| [ABC432 F](ABC432/F.md) | Candy Redistribution | 合計が 0 のグループを、できるだけ多く作る | [F.py](ABC432/F.py) |
| [ABC432 G](ABC432/G.md) | Sum of Binom(A, B) | 二項係数を階乗に分けて、たたみ込みにする | [G.py](ABC432/G.py) |
| [ABC433 A](ABC433/A.md) | Happy Birthday! 4 | 少しずつ年を増やす | [A.py](ABC433/A.py) |
| [ABC433 B](ABC433/B.md) | Nearest Taller | 左へ1人ずつさかのぼる | [B.py](ABC433/B.py) |
| [ABC433 C](ABC433/C.md) | 1122 Substring 2 | 同じ数字のかたまりに分ける | [C.py](ABC433/C.py) |
| [ABC433 D](ABC433/D.md) | 183183 | つなげる右側の桁数ごとに、余りを数える | [D.py](ABC433/D.py) |
| [ABC433 E](ABC433/E.md) | Max Matrix 2 | 大きい数から順に置き、使えるマスをためておく | [E.py](ABC433/E.py) |
| [ABC433 F](ABC433/F.md) | 1122 Subsequence 2 | 前半の最後の文字を決めると、二項係数1つになる | [F.py](ABC433/F.py) |
| [ABC433 G](ABC433/G.md) | Substring Game | 部分文字列を、状態の図にまとめてゲームを解く | [G.py](ABC433/G.py) |
| [ABC434 A](ABC434/A.md) | Balloon Trip | グラムにそろえる | [A.py](ABC434/A.py) |
| [ABC434 B](ABC434/B.md) | Bird Watching | 種類ごとに合計と個数 | [B.py](ABC434/B.py) |
| [ABC434 C](ABC434/C.md) | Flapping Takahashi | 行ける高さの範囲を持つ | [C.py](ABC434/C.py) |
| [ABC434 D](ABC434/D.md) | Clouds | ちょうど1つの雲だけのマスを数える | [D.py](ABC434/D.py) |
| [ABC434 E](ABC434/E.md) | Distribute Bunnies | ウサギを辺、座標を頂点と考える | [E.py](ABC434/E.py) |
| [ABC434 F](ABC434/F.md) | Concat (2nd) | つなげたときの大小で並べ、最後の3つだけを考える | [F.py](ABC434/F.py) |
| [ABC434 G](ABC434/G.md) | Keyboard | 右から左へ読むと、消える文字がすぐに分かる | [G.py](ABC434/G.py) |
| [ABC435 A](ABC435/A.md) | Triangular Number | 1 から N までの和 | [A.py](ABC435/A.py) |
| [ABC435 B](ABC435/B.md) | No-Divisible Range | 区間を全部調べる | [B.py](ABC435/B.py) |
| [ABC435 C](ABC435/C.md) | Domino | 倒れる一番右を更新していく | [C.py](ABC435/C.py) |
| [ABC435 D](ABC435/D.md) | Reachability Query 2 | 矢印を逆にして、黒い頂点から広げる | [D.py](ABC435/D.py) |
| [ABC435 E](ABC435/E.md) | Cover query | 塗った区間はとばす Union-Find | [E.py](ABC435/E.py) |
| [ABC435 F](ABC435/F.md) | Cat exercise | 一番高い塔で左右に分ける木 | [F.py](ABC435/F.py) |
| [ABC435 G](ABC435/G.md) | Domino Arrangement | 色ごとの DP を、合計だけで計算する | [G.py](ABC435/G.py) |
| [ABC436 A](ABC436/A.md) | o-padding | 前を o で埋める | [A.py](ABC436/A.py) |
| [ABC436 B](ABC436/B.md) | Magic Square | 書かれた手順の通りに動く | [B.py](ABC436/B.py) |
| [ABC436 C](ABC436/C.md) | 2x2 Placing | 置いたブロックの左上を集合で覚える | [C.py](ABC436/C.py) |
| [ABC436 D](ABC436/D.md) | Teleport Maze | 同じ文字へのワープは、文字ごとに1回だけ | [D.py](ABC436/D.py) |
| [ABC436 E](ABC436/E.md) | Minimum Swap | 同じ輪の中の2つを入れかえる | [E.py](ABC436/E.py) |
| [ABC436 F](ABC436/F.md) | Starry Landscape Photo | 写っている中で一番暗い星を決める | [F.py](ABC436/F.py) |
| [ABC436 G](ABC436/G.md) | Linear Inequation | 下の桁から、繰り上がりだけを覚える | [G.py](ABC436/G.py) |
| [ABC437 A](ABC437/A.md) | Feet | フィートをインチに直す | [A.py](ABC437/A.py) |
| [ABC437 B](ABC437/B.md) | Tombola | 行ごとに数えて最大 | [B.py](ABC437/B.py) |
| [ABC437 C](ABC437/C.md) | Reindeer and Sleigh 2 | 乗せると、重さと力の両方の分だけ損をする | [C.py](ABC437/C.py) |
| [ABC437 D](ABC437/D.md) | Sum of Differences | 並べておけば、絶対値が外れる | [D.py](ABC437/D.py) |
| [ABC437 E](ABC437/E.md) | Sort Arrays | 同じ数列は同じ頂点にまとめた木を、小さい順にたどる | [E.py](ABC437/E.py) |
| [ABC437 F](ABC437/F.md) | Manhattan Christmas Tree 2 | 45 度回して、4つの最大と最小を持つ | [F.py](ABC437/F.py) |
| [ABC437 G](ABC437/G.md) | Colorful Christmas Tree | 頂点ごとの順番だけを決めれば、全体の順番ができる | [G.py](ABC437/G.py) |
| [ABC438 A](ABC438/A.md) | First Contest of the Year | 7日ごとの続き | [A.py](ABC438/A.py) |
| [ABC438 B](ABC438/B.md) | Substring 2 | 重ねる場所ごとに合計する | [B.py](ABC438/B.py) |
| [ABC438 C](ABC438/C.md) | 1D puyopuyo | 同じ数が4つたまったら消す | [C.py](ABC438/C.py) |
| [ABC438 D](ABC438/D.md) | Tail of Snake | 頭、胴、尾のどこにいるかの DP | [D.py](ABC438/D.py) |
| [ABC438 E](ABC438/E.md) | Heavy Buckets | 2倍ずつ進む表で、水の量も足す | [E.py](ABC438/E.py) |
| [ABC438 F](ABC438/F.md) | Sum of Mex | 0〜k−1 を全部通るパスを数える | [F.py](ABC438/F.py) |
| [ABC438 G](ABC438/G.md) | Sum of Min | 1周分と残りに分け、輪の上の区間の質問にする | [G.py](ABC438/G.py) |
| [ABC439 A](ABC439/A.md) | 2^n - 2*n | 2の累乗 | [A.py](ABC439/A.py) |
| [ABC439 B](ABC439/B.md) | Happy Number | 同じ数にもどったら止める | [B.py](ABC439/B.py) |
| [ABC439 C](ABC439/C.md) | 2026 | 2つの平方数の和を、全部作って数える | [C.py](ABC439/C.py) |
| [ABC439 D](ABC439/D.md) | Kadomatsu Subsequence | 真ん中の番号を決めて、左右の個数を掛ける | [D.py](ABC439/D.py) |
| [ABC439 E](ABC439/E.md) | Kite | 片方で並べて、もう片方の最長増加部分列 | [E.py](ABC439/E.py) |
| [ABC439 F](ABC439/F.md) | Beautiful Kadomatsu | 最初が上りで、最後が下り | [F.py](ABC439/F.py) |
| [ABC439 G](ABC439/G.md) | Sugoroku 6 | べき乗の係数をまとめて求め、分数の和にする | [G.py](ABC439/G.py) |
| [ABC440 A](ABC440/A.md) | Octave | 2倍を Y 回 | [A.py](ABC440/A.py) |
| [ABC440 B](ABC440/B.md) | Trifecta | 番号を時間の順に並べる | [B.py](ABC440/B.py) |
| [ABC440 C](ABC440/C.md) | Striped Horse | 余りごとに合計し、輪の上を動く窓 | [C.py](ABC440/C.py) |
| [ABC440 D](ABC440/D.md) | Forbidden List 2 | リストの数を飛ばした分だけ、答えが後ろにずれる | [D.py](ABC440/D.py) |
| [ABC440 E](ABC440/E.md) | Cookies | 1番目から順に、次の候補をキューに入れる | [E.py](ABC440/E.py) |
| [ABC440 F](ABC440/F.md) | Egoism | 2倍にできるのは、大きい方から。だめな場合は1つだけ | [F.py](ABC440/F.py) |
| [ABC440 G](ABC440/G.md) | Haunted House | 1歩ずつの道順の DP。はしごで登って、またもどれる | [G.py](ABC440/G.py) |

## ABC441～450

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC441 A](ABC441/A.md) | Black Square | 縦と横の範囲 | [A.py](ABC441/A.py) |
| [ABC441 B](ABC441/B.md) | Two Languages | 使える文字だけでできているか | [B.py](ABC441/B.py) |
| [ABC441 C](ABC441/C.md) | Sake or Water | 最悪の場合、日本酒は少ないカップに入っている | [C.py](ABC441/C.py) |
| [ABC441 D](ABC441/D.md) | Paid Walk | 道の数が 4^10 しかないので、全部たどる | [D.py](ABC441/D.py) |
| [ABC441 E](ABC441/E.md) | A > B substring | 差の累積和が、前より大きい組を数える | [E.py](ABC441/E.py) |
| [ABC441 F](ABC441/F.md) | Must Buy | その商品を使う最大と、使わない最大をくらべる | [F.py](ABC441/F.py) |
| [ABC441 G](ABC441/G.md) | Takoyaki and Flip | 裏返すと 0 になることを、伝える情報に入れる | [G.py](ABC441/G.py) |
| [ABC442 A](ABC442/A.md) | Count . | i と j を数える | [A.py](ABC442/A.py) |
| [ABC442 B](ABC442/B.md) | Music Player | 音量と再生中かを持つ | [B.py](ABC442/B.py) |
| [ABC442 C](ABC442/C.md) | Peer Review | 選べない人を引いて、3人選ぶ | [C.py](ABC442/C.py) |
| [ABC442 D](ABC442/D.md) | Swap and Range Sum | 隣同士の交換なら、累積和は1か所しか変わらない | [D.py](ABC442/D.py) |
| [ABC442 E](ABC442/E.md) | Laser Takahashi | 角度を整数で正確に並べる | [E.py](ABC442/E.py) |
| [ABC442 F](ABC442/F.md) | Diagonal Separation 2 | 境目が、下の行ほど左にある | [F.py](ABC442/F.py) |
| [ABC442 G](ABC442/G.md) | Lightweight Knapsack | 重さの合計が 6 になるように、まとめて選ぶ | [G.py](ABC442/G.py) |
| [ABC443 A](ABC443/A.md) | Append s | 最後に s をつける | [A.py](ABC443/A.py) |
| [ABC443 B](ABC443/B.md) | Setsubun | 年ごとに足していく | [B.py](ABC443/B.py) |
| [ABC443 C](ABC443/C.md) | Chokutter Addiction | 開いている時間を順に足す | [C.py](ABC443/C.py) |
| [ABC443 D](ABC443/D.md) | Pawn Line | 左右から、隣 + 1 より下にならないようにする | [D.py](ABC443/D.py) |
| [ABC443 E](ABC443/E.md) | Climbing Silver | 壊せる壁かどうかは、その列の下の壁で決まる | [E.py](ABC443/E.py) |
| [ABC443 F](ABC443/F.md) | Non-Increasing Number | 余りと最後の数字の幅優先探索。むだな状態を捨てる | [F.py](ABC443/F.py) |
| [ABC443 G](ABC443/G.md) | Another Mod of Linear Problem | 「余りが k より大きい」を、切り捨ての割り算の差にする | [G.py](ABC443/G.py) |
| [ABC444 A](ABC444/A.md) | Repdigit | 文字の種類が1つ | [A.py](ABC444/A.py) |
| [ABC444 B](ABC444/B.md) | Digit Sum | 全部の数で桁の和を求める | [B.py](ABC444/B.py) |
| [ABC444 C](ABC444/C.md) | AtCoder Riko | L の候補は2つだけ | [C.py](ABC444/C.py) |
| [ABC444 D](ABC444/D.md) | Many Repunit Sum | 桁ごとに 1 の個数を数えて、繰り上がり | [D.py](ABC444/D.py) |
| [ABC444 E](ABC444/E.md) | Sparse Range | 幅 D の箱に1つずつ入れて、近い数を探す | [E.py](ABC444/E.py) |
| [ABC444 F](ABC444/F.md) | Half and Median | 「x 以上の棒」の個数を最大にする | [F.py](ABC444/F.py) |
| [ABC444 G](ABC444/G.md) | Kyoen | ガウス整数の素因数分解と、余りの世界の集計 | [G.py](ABC444/G.py) |
| [ABC445 A](ABC445/A.md) | Strong Word | 先頭と最後をくらべる | [A.py](ABC445/A.py) |
| [ABC445 B](ABC445/B.md) | Center Alignment | 左右に同じ数だけ点を足す | [B.py](ABC445/B.py) |
| [ABC445 C](ABC445/C.md) | Sugoroku Destination | 右から、行き先の答えをもらう | [C.py](ABC445/C.py) |
| [ABC445 D](ABC445/D.md) | Reconstruct Chocolate | 縦か横がぴったり同じピースから、逆に置く | [D.py](ABC445/D.py) |
| [ABC445 E](ABC445/E.md) | Many LCMs | 素数ごとに、指数の1番目と2番目 | [E.py](ABC445/E.py) |
| [ABC445 F](ABC445/F.md) | Exactly K Steps 2 | min と + の行列のべき乗 | [F.py](ABC445/F.py) |
| [ABC445 G](ABC445/G.md) | Knight Placement | 2色に分かれるマスの、最大の独立集合 | [G.py](ABC445/G.py) |
| [ABC446 A](ABC446/A.md) | Handmaid | 小文字に直して Of をつける | [A.py](ABC446/A.py) |
| [ABC446 B](ABC446/B.md) | Greedy Draft | 選ばれていない最初のもの | [B.py](ABC446/B.py) |
| [ABC446 C](ABC446/C.md) | Omelette Restaurant | 古い順の列から取り出す | [C.py](ABC446/C.py) |
| [ABC446 D](ABC446/D.md) | Max Straight | 最後の数ごとに、一番長い長さを持つ | [D.py](ABC446/D.py) |
| [ABC446 E](ABC446/E.md) | Multiple-Free Sequences | 隣り合う2つの組を頂点にして、行き先をたどる | [E.py](ABC446/E.py) |
| [ABC446 F](ABC446/F.md) | Reachable Set 2 | 頂点を番号順に加えながら、探索を続ける | [F.py](ABC446/F.py) |
| [ABC446 G](ABC446/G.md) | 221 Subsequence | 一番左から取ると決めれば、同じ数列を1回だけ数えられる | [G.py](ABC446/G.py) |
| [ABC447 A](ABC447/A.md) | Seats 2 | 1つおきに座る | [A.py](ABC447/A.py) |
| [ABC447 B](ABC447/B.md) | mpp | 一番多い文字を消す | [B.py](ABC447/B.py) |
| [ABC447 C](ABC447/C.md) | Insert and Erase A | A 以外の文字は動かせない | [C.py](ABC447/C.py) |
| [ABC447 D](ABC447/D.md) | Take ABC 2 | できかけの個数を持って、前から貪欲に | [D.py](ABC447/D.py) |
| [ABC447 E](ABC447/E.md) | Divide Graph | 高い辺から順に残し、2つになったら切る | [E.py](ABC447/E.py) |
| [ABC447 F](ABC447/F.md) | Centipede Graph | 次数で条件を言いかえて、木の直径のように求める | [F.py](ABC447/F.py) |
| [ABC447 G](ABC447/G.md) | Div. 1 & Div. 2 | 使う可能性のある候補だけを残す | [G.py](ABC447/G.py) |
| [ABC448 A](ABC448/A.md) | chmin | 今までの最小を更新したか | [A.py](ABC448/A.py) |
| [ABC448 B](ABC448/B.md) | Pepper Addiction | 残りから使えるだけ使う | [B.py](ABC448/B.py) |
| [ABC448 C](ABC448/C.md) | Except and Min | 小さい方から6個だけ覚えておく | [C.py](ABC448/C.py) |
| [ABC448 D](ABC448/D.md) | Integer-duplicated Path | 入るときに数え、出るときにもどす | [D.py](ABC448/D.py) |
| [ABC448 E](ABC448/E.md) | Simple Division | M × 10007 で割った余りを求める | [E.py](ABC448/E.py) |
| [ABC448 F](ABC448/F.md) | Authentic Traveling Salesman Problem | 細長い帯に分けて、上下にじぐざぐ | [F.py](ABC448/F.py) |
| [ABC448 G](ABC448/G.md) | Conquest | BAN しても変わらない相手をまとめ、小さいゲームにする | [G.py](ABC448/G.py) |
| [ABC449 A](ABC449/A.md) | π | 円の面積 | [A.py](ABC449/A.py) |
| [ABC449 B](ABC449/B.md) | Deconstruct Chocolate | 今の大きさを持つ | [B.py](ABC449/B.py) |
| [ABC449 C](ABC449/C.md) | Comfortable Distance | 文字ごとの個数を、窓を動かしながら持つ | [C.py](ABC449/C.py) |
| [ABC449 D](ABC449/D.md) | Make Target 2 | x を決めて、y を内側と外側に分ける | [D.py](ABC449/D.py) |
| [ABC449 E](ABC449/E.md) | A += v | 回数の少ない数が、番号順に1回ずつ加わる | [E.py](ABC449/E.py) |
| [ABC449 F](ABC449/F.md) | Grid Clipping | 黒いマスの間のすき間を、セグメント木で足す | [F.py](ABC449/F.py) |
| [ABC449 G](ABC449/G.md) | Many Repunit Sum 2 | 9倍して、10 の累乗の和に直す | [G.py](ABC449/G.py) |
| [ABC450 A](ABC450/A.md) | 3,2,1,GO | カンマでつなげる | [A.py](ABC450/A.py) |
| [ABC450 B](ABC450/B.md) | Split Ticketing | 3つの駅を全部試す | [B.py](ABC450/B.py) |
| [ABC450 C](ABC450/C.md) | Puddles | 外側の白を先に塗り、残りを数える | [C.py](ABC450/C.py) |
| [ABC450 D](ABC450/D.md) | Minimize Range | K で割った余りを、輪に並べる | [D.py](ABC450/D.py) |
| [ABC450 E](ABC450/E.md) | Fibonacci String | 前の文字列が、いつも先頭にある | [E.py](ABC450/E.py) |
| [ABC450 F](ABC450/F.md) | Strongly Connected 2 | つながらない切れ目を決めて、包除原理 | [F.py](ABC450/F.py) |
| [ABC450 G](ABC450/G.md) | Random Subtraction | 2つの数の符号の積の期待値だけを求める | [G.py](ABC450/G.py) |

## ABC451～460

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC451 A](ABC451/A.md) | illegal | 長さが5の倍数か | [A.py](ABC451/A.py) |
| [ABC451 B](ABC451/B.md) | Personnel Change | 増減を足し引きする | [B.py](ABC451/B.py) |
| [ABC451 C](ABC451/C.md) | Understory | 一番低い木から取り出す | [C.py](ABC451/C.py) |
| [ABC451 D](ABC451/D.md) | Concat Power of 2 | 短い数から、桁数ごとに全部作る | [D.py](ABC451/D.py) |
| [ABC451 E](ABC451/E.md) | Tree Distance | 候補の木は1つだけ。作って確かめる | [E.py](ABC451/E.py) |
| [ABC451 F](ABC451/F.md) | Make Bipartite 3 | 色を持つ Union-Find で、少ない方を足す | [F.py](ABC451/F.py) |
| [ABC451 G](ABC451/G.md) | Minimum XOR Walk | 輪の XOR の基底で小さくしてから、組を数える | [G.py](ABC451/G.py) |
| [ABC452 A](ABC452/A.md) | Gothec | 決まった日付か | [A.py](ABC452/A.py) |
| [ABC452 B](ABC452/B.md) | Draw Frame | はしのマスだけ黒 | [B.py](ABC452/B.py) |
| [ABC452 C](ABC452/C.md) | Fishbones | 「長さと場所」ごとに、使える文字を調べておく | [C.py](ABC452/C.py) |
| [ABC452 D](ABC452/D.md) | No-Subsequence Substring | T を含む一番短い部分の、左はしを覚える | [D.py](ABC452/D.py) |
| [ABC452 E](ABC452/E.md) | You WILL Like Sigma Problem | i mod j = i − j × ⌊i ÷ j⌋ | [E.py](ABC452/E.py) |
| [ABC452 F](ABC452/F.md) | Interval Inversion Count | 転倒数が K 以下、K − 1 以下の区間を数える | [F.py](ABC452/F.py) |
| [ABC452 G](ABC452/G.md) | 221 Substring | かたまりを1文字にして、違う部分文字列を数える | [G.py](ABC452/G.py) |
| [ABC453 A](ABC453/A.md) | Trimo | 先頭の o を取る | [A.py](ABC453/A.py) |
| [ABC453 B](ABC453/B.md) | Sensor Data Logging | 最後に保存した値を持つ | [B.py](ABC453/B.py) |
| [ABC453 C](ABC453/C.md) | Sneaking Glances | 行ける場所と、通り過ぎた回数を全部作る | [C.py](ABC453/C.py) |
| [ABC453 D](ABC453/D.md) | Go Straight | 「どの向きで来たか」も状態にする | [D.py](ABC453/D.py) |
| [ABC453 E](ABC453/E.md) | Team Division | チームの人数を決めて、だれがどちらに入れるかを数える | [E.py](ABC453/E.py) |
| [ABC453 F](ABC453/F.md) | Avoid Division | 葉だけが大切。ずらして並べると、どの辺もまたぐ | [F.py](ABC453/F.py) |
| [ABC453 G](ABC453/G.md) | Copy Query | 変わった所だけを新しく作る木 | [G.py](ABC453/G.py) |
| [ABC454 A](ABC454/A.md) | Closed interval | 両はしを含む個数 | [A.py](ABC454/A.py) |
| [ABC454 B](ABC454/B.md) | Mapping | 服の種類の数で両方分かる | [B.py](ABC454/B.py) |
| [ABC454 C](ABC454/C.md) | Straw Millionaire | 交換できるものを矢印にして、たどる | [C.py](ABC454/C.py) |
| [ABC454 D](ABC454/D.md) | (xx) | どちらも、一番短い形に直してくらべる | [D.py](ABC454/D.py) |
| [ABC454 E](ABC454/E.md) | LRUD Moving | 2行ずつの組に分けて、穴のある組だけ縦にじぐざぐ | [E.py](ABC454/E.py) |
| [ABC454 F](ABC454/F.md) | Make it Palindrome 2 | 左右の差の階段を、上がるか下がるか選ぶ | [F.py](ABC454/F.py) |
| [ABC454 G](ABC454/G.md) | Mode in the Subtree | 大きい子の分を残して、小さい方だけを加える | [G.py](ABC454/G.py) |
| [ABC455 A](ABC455/A.md) | 455 | 2つの条件 | [A.py](ABC455/A.py) |
| [ABC455 B](ABC455/B.md) | Spiral Galaxy | 1列にして逆から読む | [B.py](ABC455/B.py) |
| [ABC455 C](ABC455/C.md) | Vanish | 同じ値をまとめて、合計の大きい順に消す | [C.py](ABC455/C.py) |
| [ABC455 D](ABC455/D.md) | Card Pile Query | 「自分のすぐ下のカード」だけを覚える | [D.py](ABC455/D.py) |
| [ABC455 E](ABC455/E.md) | Unbalanced ABC Substrings | 等しいものを引き、引きすぎをもどす | [E.py](ABC455/E.py) |
| [ABC455 F](ABC455/F.md) | Merge Slimes 2 | コストは順番によらない。合計と、2乗の合計 | [F.py](ABC455/F.py) |
| [ABC455 G](ABC455/G.md) | Balanced Subarrays | ハッシュが同じ2か所を数える。種類の決まった窓に分ける | [G.py](ABC455/G.py) |
| [ABC456 A](ABC456/A.md) | Dice | 3 から 18 まで | [A.py](ABC456/A.py) |
| [ABC456 B](ABC456/B.md) | 456 | 4, 5, 6 の割り当てを全部足す | [B.py](ABC456/B.py) |
| [ABC456 C](ABC456/C.md) | Not Adjacent | 隣が違う間は、長さが 1 ずつのびる | [C.py](ABC456/C.py) |
| [ABC456 D](ABC456/D.md) | Not Adjacent 2 | 最後の文字ごとの個数を持つ | [D.py](ABC456/D.py) |
| [ABC456 E](ABC456/E.md) | Endless Holidays | 行き止まりを取り除いて、残れば無限に続く | [E.py](ABC456/E.py) |
| [ABC456 F](ABC456/F.md) | Plan Holidays | 長さ K と K + 1 の窓だけを、区切りで分けて計算 | [F.py](ABC456/F.py) |
| [ABC456 G](ABC456/G.md) | Count Holidays | 長い区間だけを、包除原理の式で計算 | [G.py](ABC456/G.py) |
| [ABC457 A](ABC457/A.md) | Array | X 番目の値 | [A.py](ABC457/A.py) |
| [ABC457 B](ABC457/B.md) | Arrays | 長さの違う列を持つ | [B.py](ABC457/B.py) |
| [ABC457 C](ABC457/C.md) | Long Sequence | どの数列の中に入るかを、長さで調べる | [C.py](ABC457/C.py) |
| [ABC457 D](ABC457/D.md) | Raise Minimum | 最小値を二分探索で決める | [D.py](ABC457/D.py) |
| [ABC457 E](ABC457/E.md) | Crossing Table Cloth | 左はしが S で一番長い布と、右はしが T で一番長い布 | [E.py](ABC457/E.py) |
| [ABC457 F](ABC457/F.md) | Second Gap | 後ろから1つずつ加え、上位2つの場所だけを見る | [F.py](ABC457/F.py) |
| [ABC457 G](ABC457/G.md) | Catch All Apples | 45度回して、最長の減少列 | [G.py](ABC457/G.py) |
| [ABC458 A](ABC458/A.md) | Chompers | 両はしから N 文字ずつ取る | [A.py](ABC458/A.py) |
| [ABC458 B](ABC458/B.md) | Count Adjacent Cells | ある方向だけ数える | [B.py](ABC458/B.py) |
| [ABC458 C](ABC458/C.md) | C Stands for Center | C を真ん中にして、のばせる長さを数える | [C.py](ABC458/C.py) |
| [ABC458 D](ABC458/D.md) | Chalkboard Median | 小さい半分と大きい半分に分けて持つ | [D.py](ABC458/D.py) |
| [ABC458 E](ABC458/E.md) | Count 123 | 2 を仕切りにして、間に 1 か 3 を入れる | [E.py](ABC458/E.py) |
| [ABC458 F](ABC458/F.md) | Critical Misread | 禁止された文字列の、どこまで来ているかを状態にする | [F.py](ABC458/F.py) |
| [ABC458 G](ABC458/G.md) | Children Yearn for the Evil Kindergarten | 後ろから、「1人増やすのに必要なメダル」の列を持つ | [G.py](ABC458/G.py) |
| [ABC459 A](ABC459/A.md) | Hell, World! | X 文字目を取り除く | [A.py](ABC459/A.py) |
| [ABC459 B](ABC459/B.md) | 459 | 電話のキーの対応 | [B.py](ABC459/B.py) |
| [ABC459 C](ABC459/C.md) | Drop Blocks | 高さが h 以上のマスの個数を持つ | [C.py](ABC459/C.py) |
| [ABC459 D](ABC459/D.md) | Adjacent Distinct String | 多い文字から、1つおきに置く | [D.py](ABC459/D.py) |
| [ABC459 E](ABC459/E.md) | Select from Subtrees | 下のリスから順に、残りから選ぶ | [E.py](ABC459/E.py) |
| [ABC459 F](ABC459/F.md) | -1, +1 | 累積和の、下にふくらんだ包みを作る | [F.py](ABC459/F.py) |
| [ABC459 G](ABC459/G.md) | Golf 2 | 座標を45度回すと、差の大きい2つの数にできる | [G.py](ABC459/G.py) |
| [ABC460 A](ABC460/A.md) | Mod While Positive | 0 になるまでくり返す | [A.py](ABC460/A.py) |
| [ABC460 B](ABC460/B.md) | Two Rings | 2つの円が交わる条件 | [B.py](ABC460/B.py) |
| [ABC460 C](ABC460/C.md) | Sushi | 小さい順に、使えるものを組にする | [C.py](ABC460/C.py) |
| [ABC460 D](ABC460/D.md) | Repeatedly Repainting | 境目からの距離の偶奇で決まる | [D.py](ABC460/D.py) |
| [ABC460 E](ABC460/E.md) | x + y ≡ x + y | y の桁数で分けると、x だけの条件になる | [E.py](ABC460/E.py) |
| [ABC460 F](ABC460/F.md) | Farthest Pair Query | 直径のはしを、セグメント木で合わせる | [F.py](ABC460/F.py) |
| [ABC460 G](ABC460/G.md) | Vertex Flip Query | 重い道に分け、同じ色が続く範囲の合計を取る | [G.py](ABC460/G.py) |

## ABC461～470

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC461 A](ABC461/A.md) | Armor | D 以下なら防ぐ | [A.py](ABC461/A.py) |
| [ABC461 B](ABC461/B.md) | The Honest Woodcutters | 対応がたがいに合っているか | [B.py](ABC461/B.py) |
| [ABC461 C](ABC461/C.md) | Variety | まず M 種類の一番よいもの、残りは高い順 | [C.py](ABC461/C.py) |
| [ABC461 D](ABC461/D.md) | Count Subgrid Sum = K | 上下の行を決めて、1列の問題にする | [D.py](ABC461/D.py) |
| [ABC461 E](ABC461/E.md) | E-liter | 行と列の「最後に塗った時刻」をくらべる | [E.py](ABC461/E.py) |
| [ABC461 F](ABC461/F.md) | Total Product is N | 約数だけを使う、違うものを選ぶナップサック | [F.py](ABC461/F.py) |
| [ABC461 G](ABC461/G.md) | Graph Problem 2026 | 重みは 0, 半分, 全部だけ。2部グラフのマッチング | [G.py](ABC461/G.py) |
| [ABC462 A](ABC462/A.md) | Secret Numbers | 数字だけ残す | [A.py](ABC462/A.py) |
| [ABC462 B](ABC462/B.md) | Gift | 受け取った側のリストに入れる | [B.py](ABC462/B.py) |
| [ABC462 C](ABC462/C.md) | Not Covered Points | X の順に見て、Y の最小が変わる回数 | [C.py](ABC462/C.py) |
| [ABC462 D](ABC462/D.md) | Accomplice | 犯行を始められる時刻ごとに、人数を数える | [D.py](ABC462/D.py) |
| [ABC462 E](ABC462/E.md) | Alternating Costs | 安い動きだけにするか、むだな動きをしないか | [E.py](ABC462/E.py) |
| [ABC462 F](ABC462/F.md) | More ABC | 残した文字の連続の長さを、状態に入れる | [F.py](ABC462/F.py) |
| [ABC462 G](ABC462/G.md) | Completely Wrong | 当たる組の選び方を多項式で掛け、包除原理 | [G.py](ABC462/G.py) |
| [ABC463 A](ABC463/A.md) | 16:9 | 比を掛け算に直す | [A.py](ABC463/A.py) |
| [ABC463 B](ABC463/B.md) | Train Reservation | 決まった列だけ調べる | [B.py](ABC463/B.py) |
| [ABC463 C](ABC463/C.md) | Tallest at the Moment | 去る時刻の順なら、残りはいつも後ろの部分 | [C.py](ABC463/C.py) |
| [ABC463 D](ABC463/D.md) | Maximize the Gap | 間の長さを決めて、終わりの早い順に選ぶ | [D.py](ABC463/D.py) |
| [ABC463 E](ABC463/E.md) | Roads and Gates | 全部のゲートを、1つの中継点につなぐ | [E.py](ABC463/E.py) |
| [ABC463 F](ABC463/F.md) | Senshuraku | 最後の最大は、今の最大 M か M + 1 | [F.py](ABC463/F.py) |
| [ABC463 G](ABC463/G.md) | Random Walk Distance | 二項係数の累積和を、近い所から順に計算 | [G.py](ABC463/G.py) |
| [ABC464 A](ABC464/A.md) | Decisive Battle | 個数をくらべる | [A.py](ABC464/A.py) |
| [ABC464 B](ABC464/B.md) | Crop | 黒のある範囲を切り取る | [B.py](ABC464/B.py) |
| [ABC464 C](ABC464/C.md) | Plumage Palette | 色ごとの個数が 0 と 1 の間で変わるときだけ数える | [C.py](ABC464/C.py) |
| [ABC464 D](ABC464/D.md) | Celester | 前の日の天気を状態にした DP | [D.py](ABC464/D.py) |
| [ABC464 E](ABC464/E.md) | Fill-Rect Query | 逆から見て、最後にそのマスを塗った操作を求める | [E.py](ABC464/E.py) |
| [ABC464 F](ABC464/F.md) | Random Vault Heist | 途中の集まりごとに、次に増える額の平均を足す | [F.py](ABC464/F.py) |
| [ABC464 G](ABC464/G.md) | Celester 2 | 隣り合わない場所を選ぶ。選び直しを「差」で持つ | [G.py](ABC464/G.py) |
| [ABC465 A](ABC465/A.md) | Supermajority | 分母を払う | [A.py](ABC465/A.py) |
| [ABC465 B](ABC465/B.md) | Parking 2 | 1時間ずつ足す | [B.py](ABC465/B.py) |
| [ABC465 C](ABC465/C.md) | Reverse Permutation | 反転する代わりに、どちらに付けるかを変える | [C.py](ABC465/C.py) |
| [ABC465 D](ABC465/D.md) | X to Y | K で割るのは、木の親へ動くこと | [D.py](ABC465/D.py) |
| [ABC465 E](ABC465/E.md) | Digit Circus | 使った数字の集まりと、3 で割った余りの桁 DP | [E.py](ABC465/E.py) |
| [ABC465 F](ABC465/F.md) | Sjeltzer? | 6次元の累積和 | [F.py](ABC465/F.py) |
| [ABC465 G](ABC465/G.md) | Sum of Mex of Mod of Linear | 続いた部分の長さと、床関数の和 | [G.py](ABC465/G.py) |
| [ABC466 A](ABC466/A.md) | Compromise | 全部マイナスか | [A.py](ABC466/A.py) |
| [ABC466 B](ABC466/B.md) | Representative Balls | 色ごとの最大 | [B.py](ABC466/B.py) |
| [ABC466 C](ABC466/C.md) | Count Close Pairs | しゃくとり法なら、質問は 2N 回以内 | [C.py](ABC466/C.py) |
| [ABC466 D](ABC466/D.md) | Placing Rooks | 行でも列でも、最後の操作だったものだけが残る | [D.py](ABC466/D.py) |
| [ABC466 E](ABC466/E.md) | Range Flip | 表と裏の切りかわりの回数を状態にする | [E.py](ABC466/E.py) |
| [ABC466 F](ABC466/F.md) | Many Mod Calculation | 0 から r までの、ひとかたまりのまま割っていく | [F.py](ABC466/F.py) |
| [ABC466 G](ABC466/G.md) | Segment Sum Constraints | 累積和の順番の式にして、多項式の和で数える | [G.py](ABC466/G.py) |
| [ABC467 A](ABC467/A.md) | Obesity | cm のまま整数でくらべる | [A.py](ABC467/A.py) |
| [ABC467 B](ABC467/B.md) | Keep the Change | 受け取らなかったお釣りの合計 | [B.py](ABC467/B.py) |
| [ABC467 C](ABC467/C.md) | Adjacent Sums (easy) | 最初の1つを決めると、残りは全部決まる | [C.py](ABC467/C.py) |
| [ABC467 D](ABC467/D.md) | Concentric Circles | 中心は、2本の垂直二等分線の交わる点 | [D.py](ABC467/D.py) |
| [ABC467 E](ABC467/E.md) | Adjacent Sums (hard) | 最初に足す数を x とすると、折れ線の最小になる | [E.py](ABC467/E.py) |
| [ABC467 F](ABC467/F.md) | Email Scheduling Optimization | 返信の遅い順に書く。セグメント木で最大を持つ | [F.py](ABC467/F.py) |
| [ABC467 G](ABC467/G.md) | Many Sweets Problem | 値の桁で下りる木に、更新できる累積和を乗せる | [G.py](ABC467/G.py) |
| [ABC468 A](ABC468/A.md) | Maximal Value | 両どなりより大きい | [A.py](ABC468/A.py) |
| [ABC468 B](ABC468/B.md) | Corridor Watch | 見られるマスに印をつける | [B.py](ABC468/B.py) |
| [ABC468 C](ABC468/C.md) | Between P and Q | 辞書順で何番目かを計算して引く | [C.py](ABC468/C.py) |
| [ABC468 D](ABC468/D.md) | Pre-Palindrome | 真ん中から広げて、2回目の違いで止める | [D.py](ABC468/D.py) |
| [ABC468 E](ABC468/E.md) | Sum of Average | 長さごとに、合計をまとめて求める | [E.py](ABC468/E.py) |
| [ABC468 F](ABC468/F.md) | Chmax | 大きい方は自動で決まる。小さい方だけを状態にする | [F.py](ABC468/F.py) |
| [ABC468 G](ABC468/G.md) | Restricted Permutation | 途中でそろわない並べ方を、引き算で求める | [G.py](ABC468/G.py) |
| [ABC469 A](ABC469/A.md) | Train Car | 後ろから数える | [A.py](ABC469/A.py) |
| [ABC469 B](ABC469/B.md) | Isolated Seats | 両はしに空席を足す | [B.py](ABC469/B.py) |
| [ABC469 C](ABC469/C.md) | Cantrip | はずれの袋が k 個になったら終わり | [C.py](ABC469/C.py) |
| [ABC469 D](ABC469/D.md) | The Big Two | 最初の決勝の2人のどちらかは、必ず入る | [D.py](ABC469/D.py) |
| [ABC469 E](ABC469/E.md) | Pro Exam Eligibility | 勝率を決めて、式を分ける | [E.py](ABC469/E.py) |
| [ABC469 F](ABC469/F.md) | GCD Maximum Spanning Tree | 大きい公約数から順に、倍数をつなぐ | [F.py](ABC469/F.py) |
| [ABC469 G](ABC469/G.md) | K-nacci Operations | 操作の列は「ずらし + 反転」。向きの周期を使う | [G.py](ABC469/G.py) |
| [ABC470 A](ABC470/A.md) | Fizz | 3の倍数だけ変える | [A.py](ABC470/A.py) |
| [ABC470 B](ABC470/B.md) | Monocolor | 一番多い色に合わせる | [B.py](ABC470/B.py) |
| [ABC470 C](ABC470/C.md) | Inc, Dec, Xor | 0 でないものだけを、本当に 1 ずつ減らす | [C.py](ABC470/C.py) |
| [ABC470 D](ABC470/D.md) | Inverse and Swap | 順列と逆順列を両方持ち、役割を入れかえる | [D.py](ABC470/D.py) |
| [ABC470 E](ABC470/E.md) | Concentration | どの組も同じ確率で取れる。残りの組と、片方だけ知っている数 | [E.py](ABC470/E.py) |
| [ABC470 F](ABC470/F.md) | Googol Swaps | つながった場所は自由。違いは偶数回かどうかだけ | [F.py](ABC470/F.py) |
| [ABC470 G](ABC470/G.md) | ΣШX | 左はしを動かし、mex の同じ範囲をまとめて直す | [G.py](ABC470/G.py) |

## ABC471～480

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC471 A](ABC471/A.md) | Nine or Nein | 4つの計算を全部調べる | [A.py](ABC471/A.py) |
| [ABC471 B](ABC471/B.md) | Survey Tabulation | 小文字にそろえて数える | [B.py](ABC471/B.py) |
| [ABC471 C](ABC471/C.md) | Cookies and Greedy Takahashi | 左右の残りを、近い方から取っていく | [C.py](ABC471/C.py) |
| [ABC471 D](ABC471/D.md) | Chargers | みんな同じ速さで増えるので、差は変わらない | [D.py](ABC471/D.py) |
| [ABC471 E](ABC471/E.md) | Sum of Square of Sum | 2乗を開いて、それぞれが何回出てくるかを数える | [E.py](ABC471/E.py) |
| [ABC471 F](ABC471/F.md) | Concat (maximize) | 長い方から K 個。先頭の 0 で縮むときだけ、最後の1つを考え直す | [F.py](ABC471/F.py) |
| [ABC471 G](ABC471/G.md) | Caeser Syllables | 隣同士の組の個数を数え、差ごとに FFT でずらす | [G.py](ABC471/G.py) |
| [ABC472 A](ABC472/A.md) | A | A 以外を点にする | [A.py](ABC472/A.py) |
| [ABC472 B](ABC472/B.md) | Break a Stick | 折る場所を全部試す | [B.py](ABC472/B.py) |
| [ABC472 C](ABC472/C.md) | On a Diet | 直近 M 日の合計を、1日ずつずらす | [C.py](ABC472/C.py) |
| [ABC472 D](ABC472/D.md) | Bomber Mad | 安全なマスを全部出発点にして、幅優先探索 | [D.py](ABC472/D.py) |
| [ABC472 E](ABC472/E.md) | Odd Cycle | 同じ深さ同士の辺から、2本の道をさかのぼる | [E.py](ABC472/E.py) |
| [ABC472 F](ABC472/F.md) | Centroid of a Slice | 三角形に分けた、面積と重心の累積和 | [F.py](ABC472/F.py) |
| [ABC472 G](ABC472/G.md) | Cascading Grid | 選んだら下も消える。最小カットで解く | [G.py](ABC472/G.py) |
| [ABC473 A](ABC473/A.md) | Second Half Sum | 後ろ半分の合計 | [A.py](ABC473/A.py) |
| [ABC473 B](ABC473/B.md) | Old Maid | 奇数枚のものだけ残る | [B.py](ABC473/B.py) |
| [ABC473 C](ABC473/C.md) | Change Schools | 自分が入って、最大と同じ以上になるクラス | [C.py](ABC473/C.py) |
| [ABC473 D](ABC473/D.md) | Coefficient Stair | 前から順に決め、行き止まりには入らない | [D.py](ABC473/D.py) |
| [ABC473 E](ABC473/E.md) | K-Divisible Subarrays | 割り切れる区間ができたら、すぐに切る | [E.py](ABC473/E.py) |
| [ABC473 F](ABC473/F.md) | A/AB Insertion | A の個数が、いつも B の個数以上 | [F.py](ABC473/F.py) |
| [ABC473 G](ABC473/G.md) | Wipeout | むだな操作の回数は、「記録の更新」の回数で決まる | [G.py](ABC473/G.py) |
| [ABC474 A](ABC474/A.md) | Not X | X と違う数 | [A.py](ABC474/A.py) |
| [ABC474 B](ABC474/B.md) | Exit Order | 10人ずつのグループ番号 | [B.py](ABC474/B.py) |
| [ABC474 C](ABC474/C.md) | Remove and Append | 最後に動かした順に、後ろに並ぶ | [C.py](ABC474/C.py) |
| [ABC474 D](ABC474/D.md) | Outweigh | 高橋君の方が多い石を、とても重くする | [D.py](ABC474/D.py) |
| [ABC474 E](ABC474/E.md) | One Time Coupon | クーポンで買う個数を決めて、足りない分は一番安い商品 | [E.py](ABC474/E.py) |
| [ABC474 F](ABC474/F.md) | Increment All Divisors | 大きい番号から決めると、目標 T の1次式になる | [F.py](ABC474/F.py) |
| [ABC474 G](ABC474/G.md) | LRUD Moving 2 | 2行か2列ずつ減らして、右の回数を合わせる | [G.py](ABC474/G.py) |
| [ABC475 A](ABC475/A.md) | mnclr | 間に o をはさむ | [A.py](ABC475/A.py) |
| [ABC475 B](ABC475/B.md) | Change | お釣りの各桁 | [B.py](ABC475/B.py) |
| [ABC475 C](ABC475/C.md) | Walk the Line | 左右のどちらかを往復、もう片方は行ったきり | [C.py](ABC475/C.py) |
| [ABC475 D](ABC475/D.md) | Alphametic Prime | 素数を全部作り、文字の同じ・違うをくらべる | [D.py](ABC475/D.py) |
| [ABC475 E](ABC475/E.md) | Quiz Competition: Qualifiers | 未確定の人は、いつも「同じ正誤の並び」の人たち | [E.py](ABC475/E.py) |
| [ABC475 F](ABC475/F.md) | Rectangle Filling | 塗られる白マスの集まりは、ぴったり囲む長方形と1対1 | [F.py](ABC475/F.py) |
| [ABC475 G](ABC475/G.md) | Has Many Divisors | D の素数を1つ選び、指数を制限する | [G.py](ABC475/G.py) |
| [ABC476 A](ABC476/A.md) | Appender | e で終わるなら r だけ | [A.py](ABC476/A.py) |
| [ABC476 B](ABC476/B.md) | Wild Card | * は何にでもなれる | [B.py](ABC476/B.py) |
| [ABC476 C](ABC476/C.md) | Third Largest Number | 大きい方の3つだけを持っておく | [C.py](ABC476/C.py) |
| [ABC476 D](ABC476/D.md) | Automat | 先に飲み物、残りのお金でデザート | [D.py](ABC476/D.py) |
| [ABC476 E](ABC476/E.md) | Min-Max Swap | 区間の最小と最大を、セグメント木で見つける | [E.py](ABC476/E.py) |
| [ABC476 F](ABC476/F.md) | Chebyshev Cafe | 大きい方の距離を、斜めの2つの距離に分ける | [F.py](ABC476/F.py) |
| [ABC476 G](ABC476/G.md) | Increasing Popcount | ブロックごとに popcount を1つ選び、だんだん小さくする | [G.py](ABC476/G.py) |
| [ABC477 A](ABC477/A.md) | Traffic Light | 輪の次の文字 | [A.py](ABC477/A.py) |
| [ABC477 B](ABC477/B.md) | Standing Outliers | 他の人全員との距離 | [B.py](ABC477/B.py) |
| [ABC477 C](ABC477/C.md) | Range Search Query | T が始まる場所を、累積和で数える | [C.py](ABC477/C.py) |
| [ABC477 D](ABC477/D.md) | Masking Tape | タイルを置くときと最後にだけ、色を確かめる | [D.py](ABC477/D.py) |
| [ABC477 E](ABC477/E.md) | Wheel Distance | 中心を通るか、輪だけを通るか | [E.py](ABC477/E.py) |
| [ABC477 F](ABC477/F.md) | Count Cells in a Window | 行の先頭からの個数の差にして、1次式を BIT で足す | [F.py](ABC477/F.py) |
| [ABC477 G](ABC477/G.md) | Frequency Query on Tree | 木の道を列の区間に直し、Mo の方法で動かす | [G.py](ABC477/G.py) |
| [ABC478 A](ABC478/A.md) | Grapes | 商と余りで配る | [A.py](ABC478/A.py) |
| [ABC478 B](ABC478/B.md) | Topping | 3つの選び方を全部試す | [B.py](ABC478/B.py) |
| [ABC478 C](ABC478/C.md) | Sort Subarray | 並べ替えた後と違う場所が、幅 K に収まるか | [C.py](ABC478/C.py) |
| [ABC478 D](ABC478/D.md) | Range Set Insertion Query | 同じ数の区間をまとめてから、いもす法 | [D.py](ABC478/D.py) |
| [ABC478 E](ABC478/E.md) | lt and le | 強連結成分にまとめ、一番長い道の長さを値にする | [E.py](ABC478/E.py) |
| [ABC478 F](ABC478/F.md) | Min-First Search | 親になれるのは、手前の続いた範囲だけ | [F.py](ABC478/F.py) |
| [ABC478 G](ABC478/G.md) | Division Point Hull | 左半分と右半分の凸包の、ミンコフスキー和 | [G.py](ABC478/G.py) |
| [ABC479 A](ABC479/A.md) | Odd Index Sum | 1つおきに足す | [A.py](ABC479/A.py) |
| [ABC479 B](ABC479/B.md) | Longest Rainy Streak | 晴れで区切る | [B.py](ABC479/B.py) |
| [ABC479 C](ABC479/C.md) | Bento Packing | 20 個なので、全部の選び方を試す | [C.py](ABC479/C.py) |
| [ABC479 D](ABC479/D.md) | Back and Forth Distance | 直接行くか、反対側へ1回寄り道するか | [D.py](ABC479/D.py) |
| [ABC479 E](ABC479/E.md) | Cut and Add | 小さい方なら全体に足して、部分木から引く | [E.py](ABC479/E.py) |
| [ABC479 F](ABC479/F.md) | Narrow Passage | 空いている場所も人と考えて、入れかえの回数を数える | [F.py](ABC479/F.py) |
| [ABC479 G](ABC479/G.md) | Tuning | 原点を通る直線に、全部の点を寄せる | [G.py](ABC479/G.py) |
| [ABC480 A](ABC480/A.md) | ADjacent | となりでないのは斜めだけ | [A.py](ABC480/A.py) |
| [ABC480 B](ABC480/B.md) | Invalid Vote | 1文字違いの候補を数える | [B.py](ABC480/B.py) |
| [ABC480 C](ABC480/C.md) | Self-Stopping Shower | お湯が止まるすき間ごとに、押す回数を数える | [C.py](ABC480/C.py) |
| [ABC480 D](ABC480/D.md) | Concatenation of Prefixes | 三角形の番号から、行と位置を求める | [D.py](ABC480/D.py) |
| [ABC480 E](ABC480/E.md) | Product-Bounded Arithmetic Sequences | 長さと最初の数を決めて、差の最大を二分探索 | [E.py](ABC480/E.py) |
| [ABC480 F](ABC480/F.md) | Cake Cutting | つながったグループが多いほど、切る回数が減る | [F.py](ABC480/F.py) |
| [ABC480 G](ABC480/G.md) | Zonal Score Minimization | 区切りの場所ごとのコストを、区間に足して持つ | [G.py](ABC480/G.py) |

## ABC481～490

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC481 A](ABC481/A.md) | Digits of A+B | 和の桁数 | [A.py](ABC481/A.py) |
| [ABC481 B](ABC481/B.md) | Polyline | 頂点と線分の途中を分けて数える | [B.py](ABC481/B.py) |
| [ABC481 C](ABC481/C.md) | Bank Accounts | 名前と番号の対応を、辞書で持つ | [C.py](ABC481/C.py) |
| [ABC481 D](ABC481/D.md) | Autopilot | コスト 0 の辺と 1 の辺の最短路 | [D.py](ABC481/D.py) |
| [ABC481 E](ABC481/E.md) | Most Brilliant Starry Sky | 直線を半回転させ、1個ずつ入れかわるのを数える | [E.py](ABC481/E.py) |
| [ABC481 F](ABC481/F.md) | Evil Shortest Path | 同じスコアの頂点をまとめて、小さい順に広げる | [F.py](ABC481/F.py) |
| [ABC481 G](ABC481/G.md) | Half-Baked | 「x より小さい個数」の式を、分割統治でまとめて足す | [G.py](ABC481/G.py) |
| [ABC482 A](ABC482/A.md) | Nigiri | 個数の偶奇 | [A.py](ABC482/A.py) |
| [ABC482 B](ABC482/B.md) | Blank Bingo | 12 本の列を全部調べる | [B.py](ABC482/B.py) |
| [ABC482 C](ABC482/C.md) | Band Count | 行と列を別々に並べて、二分探索 | [C.py](ABC482/C.py) |
| [ABC482 D](ABC482/D.md) | Wannabe Zombie | 先に近い方をゾンビにして、2人で左右に分かれる | [D.py](ABC482/D.py) |
| [ABC482 E](ABC482/E.md) | Diameter Endpoint Colors | 直径の中心から見て、違う枝の同じ色を数える | [E.py](ABC482/E.py) |
| [ABC482 F](ABC482/F.md) | Mod M Divisor | 素数ごとに、掛け算でできる輪の上を進む | [F.py](ABC482/F.py) |
| [ABC482 G](ABC482/G.md) | Degree Harmony 2 | 乱数の行列のランクで、一般のマッチングを求める | [G.py](ABC482/G.py) |
| [ABC483 A](ABC483/A.md) | Double-Sided Printing | 2ページで1枚 | [A.py](ABC483/A.py) |
| [ABC483 B](ABC483/B.md) | Flip Card Stack | 逆にして符号も変える | [B.py](ABC483/B.py) |
| [ABC483 C](ABC483/C.md) | Second Choice Election | 辞退で票が増えるのは、第二希望に選ばれた人だけ | [C.py](ABC483/C.py) |
| [ABC483 D](ABC483/D.md) | Glitchy Robot | 符号を変えると、それより後が全部ずれる | [D.py](ABC483/D.py) |
| [ABC483 E](ABC483/E.md) | Typo Pairs | 2か所をかくして、同じになる組を数える | [E.py](ABC483/E.py) |
| [ABC483 F](ABC483/F.md) | Sum of Mod of Linear | 値が B だけ下がる x を、全部の x について集める | [F.py](ABC483/F.py) |
| [ABC483 G](ABC483/G.md) | Qualification | 追加で選ばれる人たちの、重なりの平均を考える | [G.py](ABC483/G.py) |
| [ABC484 A](ABC484/A.md) | Chocolate Bar Count | 残りの行と列を掛ける | [A.py](ABC484/A.py) |
| [ABC484 B](ABC484/B.md) | Nineball | 9 があれば最小 | [B.py](ABC484/B.py) |
| [ABC484 C](ABC484/C.md) | Move One Card | 違う場所の最初と最後の間が、1つずれか | [C.py](ABC484/C.py) |
| [ABC484 D](ABC484/D.md) | Move One Card Left | 同じ列になる動かし方から、代表を1つ決める | [D.py](ABC484/D.py) |
| [ABC484 E](ABC484/E.md) | Subsegment Sum Finder | 累積和の差が L 以上 R 以下の組を数える | [E.py](ABC484/E.py) |
| [ABC484 F](ABC484/F.md) | Make them monochrome | 「まだない / 1種類だけ / 2種類以上」をセグメント木で持つ | [F.py](ABC484/F.py) |
| [ABC484 G](ABC484/G.md) | Wildcard Construction | 「今どこまで合っているか」の集まりを状態にする | [G.py](ABC484/G.py) |
| [ABC485 A](ABC485/A.md) | Same Side | 積の符号 | [A.py](ABC485/A.py) |
| [ABC485 B](ABC485/B.md) | Faucets and Drains | 全部 x の行か列を探す | [B.py](ABC485/B.py) |
| [ABC485 C](ABC485/C.md) | Different Neighbor | 同じ色が続くかたまりの、すぐ外が一番近い | [C.py](ABC485/C.py) |
| [ABC485 D](ABC485/D.md) | ABC/ABC/ABC | 2つ目の区切りを決めて、1つ目の範囲を数える | [D.py](ABC485/D.py) |
| [ABC485 E](ABC485/E.md) | Colorful Route | どの頂点も、違う色で2回来れば十分 | [E.py](ABC485/E.py) |
| [ABC485 F](ABC485/F.md) | Big Bridge | 橋を渡るのを逆向きに見て、軽い品物から増やす | [F.py](ABC485/F.py) |
| [ABC485 G](ABC485/G.md) | Similar Adjacent Subarrays | 短い幅は直接、長い幅は目印の場所で調べる | [G.py](ABC485/G.py) |
| [ABC486 A](ABC486/A.md) | Phonetic Alphabet | 文字を単語に直す | [A.py](ABC486/A.py) |
| [ABC486 B](ABC486/B.md) | Player Substitution | 集合に出し入れする | [B.py](ABC486/B.py) |
| [ABC486 C](ABC486/C.md) | Skip Lighting | K 個おきの列で、点灯のかたまりを数える | [C.py](ABC486/C.py) |
| [ABC486 D](ABC486/D.md) | Monsters | レベルごとの、体力の最小を持つ | [D.py](ABC486/D.py) |
| [ABC486 E](ABC486/E.md) | Increasing Walk | 辺を軽い順に加えて、頂点の値を直す | [E.py](ABC486/E.py) |
| [ABC486 F](ABC486/F.md) | Increasing Diversity | 空いている数を、一番近い余りでうめる | [F.py](ABC486/F.py) |
| [ABC486 G](ABC486/G.md) | Automaton Testing | 足りない通り道を、最小費用流で足す | [G.py](ABC486/G.py) |
| [ABC487 A](ABC487/A.md) | Inch | 100 倍して整数でくらべる | [A.py](ABC487/A.py) |
| [ABC487 B](ABC487/B.md) | D/vided by 2 | 合計は 2A に届かない | [B.py](ABC487/B.py) |
| [ABC487 C](ABC487/C.md) | Melonpan | 何番目かの偶奇は、マスの場所で決まる | [C.py](ABC487/C.py) |
| [ABC487 D](ABC487/D.md) | Two stamps | 一番小さいマスと一番大きいマスの相手は決まっている | [D.py](ABC487/D.py) |
| [ABC487 E](ABC487/E.md) | D//v//sible | 9 を並べた数は、桁数の周期で割り切れる | [E.py](ABC487/E.py) |
| [ABC487 F](ABC487/F.md) | Uninchet | 辺をどちらの頂点でぬるかを決める、木の DP | [F.py](ABC487/F.py) |
| [ABC487 G](ABC487/G.md) | D///v///s///ble | ホールの条件を、全部の組について一度に調べる | [G.py](ABC487/G.py) |
| [ABC488 A](ABC488/A.md) | AB | 1文字目と2文字目を別々に調べる | [A.py](ABC488/A.py) |
| [ABC488 B](ABC488/B.md) | Abstract | 出てくる文字を1回ずつ | [B.py](ABC488/B.py) |
| [ABC488 C](ABC488/C.md) | Swap to Gather 2 | 集める場所の窓の中に、もう何個あるか | [C.py](ABC488/C.py) |
| [ABC488 D](ABC488/D.md) | Moving Rooms | 何回も動いた後に、同じ部屋にいるか | [D.py](ABC488/D.py) |
| [ABC488 E](ABC488/E.md) | High Average Segments | 答えを決めて引き算し、転倒数を数える | [E.py](ABC488/E.py) |
| [ABC488 F](ABC488/F.md) | Visible Numbers | 2つの数が両方見える確率を、カードでつなぐ | [F.py](ABC488/F.py) |
| [ABC488 G](ABC488/G.md) | Simple Math ? | たてと横を入れかえて、直線の下の点を数える | [G.py](ABC488/G.py) |
| [ABC489 A](ABC489/A.md) | Advent Calendar | 24 から引く | [A.py](ABC489/A.py) |
| [ABC489 B](ABC489/B.md) | Matchups | 小さい番号を前にそろえる | [B.py](ABC489/B.py) |
| [ABC489 C](ABC489/C.md) | Meeting Room Reservation | 予約の前か、予約の後 | [C.py](ABC489/C.py) |
| [ABC489 D](ABC489/D.md) | Christmas Wish Exchange | 希望どおりにもらう人は、輪を作る | [D.py](ABC489/D.py) |
| [ABC489 E](ABC489/E.md) | Two Santas | 残りをおおえる相手を、始まりの順に数える | [E.py](ABC489/E.py) |
| [ABC489 F](ABC489/F.md) | Koch Curve | 6つの向きに何回進むかだけを数える | [F.py](ABC489/F.py) |
| [ABC489 G](ABC489/G.md) | LCA Hash | 番号で作る木を合わせ、となり同士の組を区切りの場所に持つ | [G.py](ABC489/G.py) |
| [ABC490 A](ABC490/A.md) | Checkout for Merchandise | 値段 × 個数を足す | [A.py](ABC490/A.py) |
| [ABC490 B](ABC490/B.md) | Ring of Can Badges | ずらし方を全部試す | [B.py](ABC490/B.py) |
| [ABC490 C](ABC490/C.md) | Belt's Can Badge | 1列ごとに、上・下・なしの3つの場合 | [C.py](ABC490/C.py) |
| [ABC490 D](ABC490/D.md) | Colored Passage Seals | 8色なので、買うシールの組を全部試す | [D.py](ABC490/D.py) |
| [ABC490 E](ABC490/E.md) | Buying in Bulk, Little by Little | 一番古いまとめ買いから終わらせる | [E.py](ABC490/E.py) |
| [ABC490 F](ABC490/F.md) | Circular Lights | となりとの差を見て、K 個おきの輪ごとに決める | [F.py](ABC490/F.py) |
| [ABC490 G](ABC490/G.md) | Line of 8 Colors | 色の順番を全部試し、ぶつかったかたまりを合わせる | [G.py](ABC490/G.py) |
