import sys
input = sys.stdin.readline

N = int(input())
S = input().strip()
letters = "abcdefghijklmnopqrstuvwxyz"
now = letters  # now[k] = 最初の k 番目の文字が、今は何か
for _ in range(int(input())):
    c, d = input().split()
    now = now.replace(c, d)
print(S.translate(str.maketrans(letters, now)))
