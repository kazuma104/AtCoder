N = int(input())
t, a = 1, 1
for _ in range(N):
    T, A = map(int, input().split())
    # t/T と a/A の切り上げの、大きい方
    k = max((t + T - 1) // T, (a + A - 1) // A)
    t, a = T * k, A * k
print(t + a)
