import re

N, K = map(int, input().split())
S = input()
S = re.sub(r"\?(?=o)", ".", S)  # o の直前の ?
S = re.sub(r"(?<=o)\?", ".", S)  # o の直後の ?
rest = K - S.count("o")
most = sum((len(m) + 1) // 2 for m in re.findall(r"\?+", S))
if rest == 0:
    S = S.replace("?", ".")
elif rest == most:

    def fill(m):
        n = len(m[0])
        return "o." * (n // 2) + "o" if n % 2 == 1 else m[0]

    S = re.sub(r"\?+", fill, S)
print(S)
