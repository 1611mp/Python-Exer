# Find the total sum of digits

def find_sum(nums):
    total = 0
    for digit in str(nums):
        total += int(digit)
    return total

print(find_sum(12345))
