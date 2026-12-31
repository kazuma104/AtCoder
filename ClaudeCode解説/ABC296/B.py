for i in range(8):
    S = input()
    j = S.find("*")
    if j >= 0:
        print("abcdefgh"[j] + str(8 - i))
