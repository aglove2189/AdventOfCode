from get_data import get_data

data = get_data(2026, 2)


def run(data):
    w = "roygbv"
    dist = 0
    curr = "r"
    for i in data:
        dist += (w.index(i) - w.index(curr)) % 6 or 6
        curr = i
    return dist


print(run(data))
print(run("".join(sorted(data, key="rvbgyo".index))))
