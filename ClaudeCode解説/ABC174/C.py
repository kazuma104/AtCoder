K = int(input())
remainder = 0
answer = -1
for i in range(1, K + 1):
    remainder = (remainder * 10 + 7) % K
    if remainder == 0:
        answer = i
        break
print(answer)
