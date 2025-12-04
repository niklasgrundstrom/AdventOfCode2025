from typing import Sequence, List

total_sum = 0

def max_subseq_of_len(nums: Sequence[int], k: int) -> List[int]:
    n = len(nums)
    if k > n:
        raise ValueError("Incorrect input")
    
    drop = n - k
    stack: List[int] = []

    for x in nums:
        while drop > 0 and stack and stack[-1] < x:
            stack.pop()
            drop -= 1
        stack.append(x)

    return stack[:k]

def find_largest_twelve(nums: Sequence[int]) -> int:
    subseq = max_subseq_of_len(nums, 12)
    result = 0
    for d in subseq:
        result = result * 10 + d
    return result


with open("Day3/real_input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        nums = [int(ch) for ch in line]
        # print("Nums: ", nums)
        total_sum += find_largest_twelve(nums)

print("Total sum is: ", total_sum)