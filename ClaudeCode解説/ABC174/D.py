def main():
    N = int(input())
    S = input()

    # 最終形は RR...RWW...W。赤の個数 r が境目になる
    r = S.count("R")
    # 左の r 個に混ざっている白の数だけ、右側の赤と交換する
    print(S[:r].count("W"))


if __name__ == "__main__":
    main()
