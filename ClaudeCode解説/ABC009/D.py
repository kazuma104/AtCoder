import numpy as np


def multiply(X, Y):
    # 掛け算を AND、足し算を XOR にした行列の積
    result = np.zeros((X.shape[0], Y.shape[1]), dtype=np.uint32)
    for i in range(X.shape[0]):
        result[i] = np.bitwise_xor.reduce(X[i][:, None] & Y, axis=0)
    return result


K, M = map(int, input().split())
A = list(map(int, input().split()))
C = list(map(int, input().split()))

if M <= K:
    print(A[M - 1])
else:
    ONE = 2**32 - 1  # AND しても値が変わらない数
    step = np.zeros((K, K), dtype=np.uint32)  # 1項進める行列
    step[0] = np.array(C, dtype=np.uint32)
    for i in range(1, K):
        step[i, i - 1] = ONE

    # 新しい項が上に来るように縦に並べる
    vector = np.array(A[::-1], dtype=np.uint32).reshape(K, 1)

    times = M - K
    while times > 0:
        if times & 1:
            vector = multiply(step, vector)
        step = multiply(step, step)
        times >>= 1
    print(int(vector[0, 0]))
