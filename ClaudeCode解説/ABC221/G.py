N, A, B = map(int, input().split())
D = list(map(int, input().split()))
S = sum(D)

sums = [1]  # sums[i] の x ビット目 = 最初の i 個で合計 x を作れるか
for d in D:
    sums.append(sums[-1] | sums[-1] << d)


def choose(target):
    # 合計が target になる選び方（選ぶ・選ばないのリスト）
    if target % 2 == 1 or target < 0:
        return None
    target //= 2
    if not sums[N] >> target & 1:
        return None
    result = [False] * N
    for i in range(N - 1, -1, -1):
        if not sums[i] >> target & 1:  # i 個目を選ばないと作れない
            result[i] = True
            target -= D[i]
    return result


P = choose(S + A + B)
Q = choose(S + A - B)
if P is None or Q is None:
    print("No")
else:
    print("Yes")
    name = {(True, True): "R", (False, False): "L", (True, False): "U", (False, True): "D"}
    print("".join(name[x] for x in zip(P, Q)))
