S = input()
words = ("dream", "dreamer", "erase", "eraser")

end = len(S)  # ここより後ろは調べ終わった
while end > 0:
    for word in words:
        if S.endswith(word, 0, end):
            end -= len(word)
            break
    else:  # どれにも当てはまらない
        break
print("YES" if end == 0 else "NO")
