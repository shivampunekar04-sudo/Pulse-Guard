"""Synthetic active-high samples at 1 kHz, including a release glitch."""
from itertools import accumulate
edges = {3,4,6,7,8,19,21,38,39,41}
for t, count in enumerate(accumulate(int(i in edges) for i in range(51))):
    print(t, count % 2, sep=",")
