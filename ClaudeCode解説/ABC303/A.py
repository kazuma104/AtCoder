def f(s):
    return s.replace("l", "1").replace("o", "0")

N = int(input())
print("Yes" if f(input()) == f(input()) else "No")
