N = int(input())
n = len(bin(N)) - 2  # 2進数での桁数

# n が奇数なら、高橋君は大きく、青木君は小さくしたい
takahashi_big = (n % 2 == 1)

x = 1
turn = 0  # 0 が高橋君、1 が青木君
while True:
    big = takahashi_big if turn == 0 else not takahashi_big
    x = 2 * x + 1 if big else 2 * x
    if x > N:
        break
    turn = 1 - turn

# 最後に操作した人の負け
print("Aoki" if turn == 0 else "Takahashi")
