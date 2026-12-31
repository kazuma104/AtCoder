import re

S = input()
print(re.sub("W+A", lambda m: "A" + "C" * (len(m[0]) - 1), S))
