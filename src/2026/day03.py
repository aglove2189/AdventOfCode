from get_data import get_data

data = get_data(2026, 3).split()

trees = set((x, y) for y, r in enumerate(data) for x, c in enumerate(r) if c == "#")

p1 = 0
for x, y in trees:
    trs = [tx for tx, ty in trees if ty == y and tx > x]
    p1 += sum((x, y + (d := tx - x)) in trees and (tx, y + d) in trees for tx in trs)
print(p1)

p2 = 0
for ax, ay in trees:
    for bx, by in trees:
        dx, dy = bx - ax, by - ay
        if dx > 0 and dy >= 0:
            p2 += (ax - dy, ay + dx) in trees and (bx - dy, by + dx) in trees
print(p2)
