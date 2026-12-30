S = input()
K = int(input())

for c in S[:K]:
    if c != "1":
        print(c)
        break
else:
    print(1)
