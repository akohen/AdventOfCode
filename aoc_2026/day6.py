from collections import defaultdict
from pathlib import Path


def part1(nodes):
    layer, seen = {k for k,v in nodes.items() if len(v) == 2}, set()
    while len(layer) > 1:
        next_layer = set()
        for key in layer:
            seen.add(key)
            for connect in nodes[key]:
                if connect not in seen:
                    next_layer.add(connect)
        layer = next_layer
    return int(layer.pop())


def part2(nodes):
    corners = [k for k,v in nodes.items() if len(v) == 2]
    distances = defaultdict(dict) # distance of each point from each corner
    for corner in corners:
        to_open, depth = [corner], 0
        while len(to_open) > 0:
            next_depth = set()
            for point in to_open:
                distances[point][corner] = depth
                for connect in nodes[point]:
                    if corner not in distances[connect]:
                        next_depth.add(connect)
            to_open = next_depth
            depth += 1

    a = distances[corners[0]]
    c = sorted(a, key=a.get) # type: ignore
    N = max(a.values())//2
    p = {
        point:(
            (distances[point][c[0]] - distances[point][c[1]] + N)//2,
            (distances[point][c[0]] - distances[point][c[2]] + N)//2)
        for point in distances
    }

    if N == 2:
        p4, targets = p['7'], [(11,20), (10,22), (12,20)]
    else:
        p4, targets = p['2026'], [(47,30), (29,59), (56,35)]
    ux = p['2'][0] - p['1'][0]
    uy = p['2'][1] - p['1'][1]

    vx = p['3'][0] - p['1'][0]
    vy = p['3'][1] - p['1'][1]

    wx = p4[0] - p['1'][0]
    wy = p4[1] - p['1'][1]

    delta = ux * vy - uy * vx

    a = wx * vy - wy * vx
    b = ux * wy - uy * wx

    A1, A2, A3 = targets

    x = A1[0] + (
        a * (A2[0] - A1[0]) +
        b * (A3[0] - A1[0])
    ) // delta

    y = A1[1] + (
        a * (A2[1] - A1[1]) +
        b * (A3[1] - A1[1])
    ) // delta

    return f"{x},{y}"


def parse(file):
    nodes = defaultdict(list)
    for source, ends in (line.split('-') for line in file.splitlines()):
        for end in ends.split(','):
            nodes[source].append(end)
            nodes[end].append(source)
    return nodes


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
