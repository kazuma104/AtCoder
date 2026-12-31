N = int(input())
S = input()
t = S.count("T")
a = N - t
if t > a:
    print("T")
elif a > t:
    print("A")
else:
    print("A" if S[-1] == "T" else "T")
