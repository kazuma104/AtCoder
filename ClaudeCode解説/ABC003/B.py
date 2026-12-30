S = input()
T = input()


def can_match(s, t):
    if s == t:
        return True
    if s == "@" and t in "atcoder":
        return True
    if t == "@" and s in "atcoder":
        return True
    return False


if all(can_match(s, t) for s, t in zip(S, T)):
    print("You can win")
else:
    print("You will lose")
