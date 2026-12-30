n = int(input())
a = list(map(int, input().split()))


def cost(sign):
    # 最初の合計の符号を sign にしたときの操作回数
    total = 0
    count = 0
    for x in a:
        total += x
        if total * sign <= 0:  # 求める符号になっていない
            count += abs(sign - total)
            total = sign
        sign = -sign
    return count


print(min(cost(1), cost(-1)))
