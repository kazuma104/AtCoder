from itertools import permutations


def main():
    N = int(input())
    R = input()
    C = input()
    patterns = []
    for a, b, c in permutations(range(N), 3):
        row = ["."] * N
        row[a], row[b], row[c] = "A", "B", "C"
        patterns.append("".join(row))
    grid = []
    column = [""] * N  # 列ごとの、上から順の文字

    def search(i):
        if i == N:
            return all(len(c) == 3 for c in column)
        for row in patterns:
            if row.strip(".")[0] != R[i]:
                continue
            if any(
                x != "." and (x in column[j] or (column[j] == "" and x != C[j]))
                for j, x in enumerate(row)
            ):
                continue
            old = column[:]
            for j, x in enumerate(row):
                if x != ".":
                    column[j] += x
            grid.append(row)
            if search(i + 1):
                return True
            grid.pop()
            column[:] = old
        return False

    if search(0):
        print("Yes")
        print("\n".join(grid))
    else:
        print("No")


main()
