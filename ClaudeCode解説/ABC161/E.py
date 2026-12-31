N, K, C = map(int, input().split())
S = input()


def schedule(s):
    # 前から順に、できるだけ早く K 回働く日
    days = []
    i = 0
    while len(days) < K:
        if s[i] == "o":
            days.append(i)
            i += C
        i += 1
    return days


left = schedule(S)
right = [N - 1 - i for i in schedule(S[::-1])][::-1]
for a, b in zip(left, right):
    if a == b:
        print(a + 1)
