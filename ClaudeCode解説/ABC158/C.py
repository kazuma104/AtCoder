A, B = map(int, input().split())
answer = -1
for price in range(1, 2001):
    if price * 8 // 100 == A and price * 10 // 100 == B:
        answer = price
        break
print(answer)
