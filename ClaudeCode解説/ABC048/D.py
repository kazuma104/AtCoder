s = input()

last = 1 if s[0] == s[-1] else 0  # 終わりの長さの偶奇
moves = (len(s) - last) % 2  # 取り除く回数の偶奇
print("First" if moves == 1 else "Second")
