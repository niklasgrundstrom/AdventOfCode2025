total_sum = 0

def find_highest_pair(nums: list[int]) -> int:
    highest_pair = 0
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            curr_pair = int(str(nums[i]) + str(nums[j]))
            if curr_pair > highest_pair:
                highest_pair = curr_pair

    return highest_pair

with open("Day3/real_input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        nums = [int(ch) for ch in line]
        # print("Nums: ", nums)
        total_sum += find_highest_pair(nums)


print("Total sum is: ", total_sum)