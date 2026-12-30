N = int(input())
S = input()
longest = max(len(part) for part in S.split("-"))
if "-" not in S or longest == 0:
    print(-1)
else:
    print(longest)
