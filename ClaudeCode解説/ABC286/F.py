lengths = [4, 9, 5, 7, 11, 13, 17, 19, 23]
A = []
for c in lengths:
    s = len(A) + 1  # この輪の最初の番号
    A += [s + (i + 1) % c for i in range(c)]
print(len(A))
print(*A, flush=True)

B = list(map(int, input().split()))
x, product = 0, 1
s = 0
for c in lengths:
    r = B[s] - (s + 1)  # 輪の最初から何個進んだか = N を c で割った余り
    while x % c != r:
        x += product  # 前の条件をくずさないように増やす
    product *= c
    s += c
print(x, flush=True)
