N = int(input())
a = list(map(int, input().split()))

order = sorted(range(N), key=lambda i: a[i], reverse=True)
for i in order:
    print(i + 1)
