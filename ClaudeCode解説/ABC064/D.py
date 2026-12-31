N = int(input())
S = input()

opened = 0  # まだ閉じていない ( の数
need_left = 0  # 足りない ( の数
for c in S:
    if c == "(":
        opened += 1
    elif opened > 0:
        opened -= 1
    else:
        need_left += 1
print("(" * need_left + S + ")" * opened)
