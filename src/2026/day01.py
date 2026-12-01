from collections import Counter
from math import prod

from get_data import get_data

data = list(map(int, get_data(2026, 1).split()))

c = [x for x, _ in Counter(data).most_common()]

print(prod(c[:3]))
print(prod(c[-3:]))
