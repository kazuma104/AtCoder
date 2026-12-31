N, K = map(int, input().split())

zero = N // K  # 余りが 0 の数の個数
ans = zero**3
if K % 2 == 0:
    half = (N + K // 2) // K  # 余りが K/2 の数の個数
    ans += half**3
print(ans)
