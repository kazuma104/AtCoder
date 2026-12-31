X = input().replace("ch", " ")
print("YES" if all(c in "oku " for c in X) else "NO")
