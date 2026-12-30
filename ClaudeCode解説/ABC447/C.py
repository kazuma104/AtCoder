import re

S = input()
T = input()
if S.replace("A", "") != T.replace("A", ""):
    print(-1)
else:
    s = re.split("[^A]", S)  # A 以外の文字で区切る
    t = re.split("[^A]", T)
    print(sum(abs(len(a) - len(b)) for a, b in zip(s, t)))
