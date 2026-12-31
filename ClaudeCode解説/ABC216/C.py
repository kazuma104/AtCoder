N = int(input())
magic = []
while N > 0:
    if N % 2 == 0:
        N //= 2
        magic.append("B")
    else:
        N -= 1
        magic.append("A")
print("".join(reversed(magic)))
