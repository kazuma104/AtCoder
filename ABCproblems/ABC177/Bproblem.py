S = input()
T = input()

mindiff = 1000
for i in range(len(S)-len(T)+1):
    diff = 0
    for j in range(len(T)):
        if S[j+i]!=T[j]:
            diff += 1
    mindiff = min(mindiff, diff)

print(mindiff)