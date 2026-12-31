N = int(input())
one = ten = hundred = 0
for a in map(int, input().split()):
    x = -a % 1000
    one += x % 10
    ten += x // 10 % 10
    hundred += x // 100
print(one, ten, hundred)
