import sys
import numpy as np

lines = sys.stdin.read().split()
N = int(lines[0])
A = np.array([np.frombuffer(s.encode(), dtype=np.uint8) - 48 for s in lines[1:]], dtype=np.float32)
two = A @ A  # i から j へ、2 本の辺で行く方法の数
print(int((two * A).sum(dtype=np.float64)) // 6)
