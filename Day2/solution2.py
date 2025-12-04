def has_repeated_pattern(x: int) -> bool:
    s = str(x)
    return len(s) > 1 and s in (s + s)[1:-1]

def sum_repeated_numbers_in_range(start: int, end: int) -> int:
    total = 0
    for n in range(start, end + 1):
        if has_repeated_pattern(n):
            total += n
    return total

def process_file(filename: str) -> int:
    with open(filename) as f:
        line = f.readline().strip()

    if not line:
        return 0
    
    total_sum = 0

    range_specs = line.split(',')

    for spec in range_specs:
        spec = spec.strip()
        if not spec:
            continue

        start_str, end_str = spec.split('-',1)
        start = int(start_str)
        end = int(end_str)

        range_sum = sum_repeated_numbers_in_range(start, end)
        total_sum += range_sum

        # print(f"Range {start}-{end}: sum of numbers with repeated patterns: {range_sum}")

    return total_sum

if __name__ == "__main__":
    grand_total = process_file("Day2/real_input.txt")
    print("Total sum over all ranges: ", grand_total)