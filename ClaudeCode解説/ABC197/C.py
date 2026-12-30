N = int(input())
A = list(map(int, input().split()))
states = [(0, A[0])]  # (終わった区間の XOR, 今の区間の OR)
for a in A[1:]:
    join = [(x, o | a) for x, o in states]  # 今の区間に入れる
    cut = [(x ^ o, a) for x, o in states]  # ここで切る
    states = join + cut
print(min(x ^ o for x, o in states))
