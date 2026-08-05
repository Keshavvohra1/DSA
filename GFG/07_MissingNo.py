# GFG: Array contains numbers from 1 to n+1 with one number missing.
# Formula: (n + 1) * (n + 2) // 2

# LeetCode: Array contains numbers from 0 to n with one number missing.
# Formula: n * (n + 1) // 2

arr = [3, 0, 1]

def missingNum(arr):
    n = len(arr)

    temp = sum(arr)

    # LeetCode
    sm = n * (n + 1) // 2

    # For GFG
    # sm = (n + 1) * (n + 2) // 2

    return sm - temp

print(missingNum(arr))