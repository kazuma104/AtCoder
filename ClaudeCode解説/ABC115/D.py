N, X = map(int, input().split())

layers = [1]  # レベルごとの層の数
patties = [1]  # レベルごとのパティの数
for _ in range(N):
    layers.append(layers[-1] * 2 + 3)
    patties.append(patties[-1] * 2 + 1)


def eat(L, x):
    if x <= 0:
        return 0
    if L == 0:
        return 1
    middle = layers[L - 1] + 2  # 真ん中のパティの位置
    if x < middle:
        return eat(L - 1, x - 1)
    if x == middle:
        return patties[L - 1] + 1
    # 一番上のバンまで食べる場合も、下のレベルの全部で止まる
    return patties[L - 1] + 1 + eat(L - 1, min(x - middle, layers[L - 1]))


print(eat(N, X))
