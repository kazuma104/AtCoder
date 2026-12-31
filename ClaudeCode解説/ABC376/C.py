N = int(input())
A = sorted(map(int, input().split()), reverse=True)
B = sorted(map(int, input().split()), reverse=True) + [0]
bought = 0  # 買った箱の大きさ
j = 0
for a in A:
    if a <= B[j]:
        j += 1
    elif bought == 0:
        bought = a
    else:
        bought = -1
        break
print(bought)
