N = input()

nine = 0
for i in range(len(N)):
    nine += int(N[i])

print("Yes" if nine%9==0 else "No")
