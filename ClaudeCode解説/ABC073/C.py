N = int(input())
paper = set()
for _ in range(N):
    a = int(input())
    if a in paper:
        paper.remove(a)
    else:
        paper.add(a)
print(len(paper))
