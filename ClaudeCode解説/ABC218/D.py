import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    points = sorted(zip(data[1::2], data[2::2]))
    exists = set(points)
    count = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            if x1 < x2 and y1 < y2 and (x1, y2) in exists and (x2, y1) in exists:
                count += 1
    print(count)


main()
