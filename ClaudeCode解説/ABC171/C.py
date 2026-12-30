N = int(input())
name = ""
while N > 0:
    N -= 1
    name = chr(97 + N % 26) + name
    N //= 26
print(name)
