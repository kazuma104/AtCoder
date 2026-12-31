N = int(input())
S = input()
T = "b"
K = 0
while len(T) < N:
    K += 1
    if K % 3 == 1:
        T = "a" + T + "c"
    elif K % 3 == 2:
        T = "c" + T + "a"
    else:
        T = "b" + T + "b"
print(K if T == S else -1)
