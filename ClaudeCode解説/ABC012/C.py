N = int(input())
missing = 2025 - N  # 足し忘れた答え

for a in range(1, 10):
    for b in range(1, 10):
        if a * b == missing:
            print(a, "x", b)
