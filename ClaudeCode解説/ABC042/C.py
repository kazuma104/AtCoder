N, K = map(int, input().split())
dislikes = set(input().split())  # 文字のまま持つ

pay = N
while any(ch in dislikes for ch in str(pay)):
    pay += 1
print(pay)
