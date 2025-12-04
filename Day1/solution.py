current_val = 50
password = 0
turns = 0
unwrapped = current_val

def ceil_div(x: int, d: int) -> int:
    return -((-x) // d)

def count_turns_between(old_unwrapped: int, new_unwrapped: int) -> int:
    if new_unwrapped > old_unwrapped:
        return (new_unwrapped // 100) - (old_unwrapped // 100)
    
    elif new_unwrapped < old_unwrapped:
        old_ceil = ceil_div(old_unwrapped, 100)
        new_ceil = ceil_div(new_unwrapped, 100)
        return old_ceil - new_ceil
    
    else:
        return 0

with open("Day1/real_input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        op = line[0].upper()
        amount = int(line[1:])

        old_value = current_val

        if op == "R":
            delta = amount
            current_val = (current_val + amount) % 100
        elif op == "L":
            delta = -amount
            current_val = (current_val - amount) % 100
        else:
            raise ValueError(f"Okänt fel uppståt: {line}")

        old_unwrapped = unwrapped
        new_unwrapped = old_unwrapped + delta

        step_turns = count_turns_between(old_unwrapped, new_unwrapped)
        turns += step_turns

        # print("Gammalt: ", old_unwrapped, " delta: ", delta, " nytt: ", new_unwrapped) # För felsökning

        unwrapped = new_unwrapped

        if current_val == 0:
            password += 1

print("Solution: ", password)
print("Turns: ", turns)

