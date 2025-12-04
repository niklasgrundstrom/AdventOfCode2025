from typing import Set, Tuple


DIRS_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

with open("Day4/real_input.txt") as f:
    hash_cells: Set[Tuple[int, int]] = set()
    
    for r, line in enumerate(f):
        line.rstrip("\n")
        for c, ch in enumerate(line):
            if ch == '@':
                hash_cells.add((r,c))

    result = []
    for r, c in hash_cells:
        count = 0
        for dr, dc in DIRS_8:
            if (r + dr, c + dc) in hash_cells:
                count += 1
        if count < 4:
            result.append((r,c,))

    print("Result: ", len(result))