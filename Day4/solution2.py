from typing import List, Set, Tuple


DIRS_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

def in_bounds(r: int, c: int, rows: int, cols: int) -> bool:
    return 0 <= r < rows and 0 <= c < cols

def prune_grid(grid: List[List[str]], threshold: int) -> None:
    neighbor_count = 

def read_grid_from_file(filename: str) -> List[List[str]]:
    grid: List[List[str]] = []
    with open(filename) as f:
        for line in f:
            line = line.rstrip('\n')
            if not line:
                continue
            grid.append(list(line))
    return grid
    

if __name__ == "__main__":
    grid = read_grid_from_file("Day4/test_input.txt")

    prune_grid(grid, threshold = 4)