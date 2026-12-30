def main():
    N = int(input())
    C = [0] + list(map(int, input().split()))
    cheapest = min(C[1:])
    K = N // cheapest
    if K == 0:
        print(0)
        return
    answer = []
    d = 9
    for rest in range(K - 1, -1, -1):  # この後の桁数
        # 残りのお金は減る一方なので、大きい数字に戻る必要はない
        while N - C[d] < rest * cheapest:
            d -= 1
        N -= C[d]
        answer.append(str(d))
    print("".join(answer))


main()
