A, B, C = map(int, input().split())
x = B // C * C
print(x if x >= A else -1)
