# 1. Largest Element
arr = [-5, -2, -10, -1]
largest = arr[0]

for num in arr[1:]:
    if num > largest:
        largest = num

print(f"Largest: {largest}")


# 2. Smallest Element
arr = [-4, -9, -2, -15]
smallest = arr[0]

for num in arr[1:]:
    if num < smallest:
        smallest = num

print(f"Smallest: {smallest}")


# 3. Count Occurrences
arr = [2, 5, 2, 8, 2, 9]
target = 2
count = 0

for num in arr:
    if num == target:
        count += 1

print(f"Count occurrences: {count}")


# 4. Find the index of target value
arr = [4, 7, 2, 9, 2]
target = 2
n = len(arr)

found = False

for i in range(n):
    if arr[i] == target:
        print(f"Target value at index: {i}")
        found = True
        break

if not found:
    print(-1)


# 5. Find the second largest number
arr = [10, 5, 8, 20, 3]
first = float('-inf')
second = float('-inf')

for num in arr:
    if num > first:
        second = first
        first = num

    elif num > second and num != first:
        second = num

print(f"Second largest: {second}")

# 6. Find the smallest and second smallest element in an array
arr = [7, 3, 9, 2, 5]
smallest = float('inf')
second_smallest = float('inf')

for num in arr:
    if num < smallest:
        second_smallest = smallest
        smallest = num

    elif num < second_smallest and num != smallest:
        second_smallest = num

print(f"First small: {smallest}, Second smallest: {second_smallest}")


# 7. Reverse an array
arr = [1,2,3,4,5]
n = len(arr)
left, right = 0, n - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

print(f"Reverse of array: {arr}")


# 8. Check if array is sorted
def check_if_sorted(arr):
    n = len(arr)

    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            return False

    return True

arr = [1,2,3,4,5]
print(f"Is array sorted? {check_if_sorted(arr)}")


# 9. Remove Duplicates
arr = [1,2,2,3,3,4,5]
n = len(arr)
ans = []

for num in arr:
    if num not in ans:
        ans.append(num)

print(f"Unique array: {ans}")


# 10. Move zeros to the end
arr = [0, 1, 0, 3, 12]
left = 0

for right in range(1, len(arr)):
    if arr[right] != 0:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1

print(f"Result: {arr}")


# 11. Rotate array by 1
arr = [1,2,3,4,5]
first = arr[0]

for i in range(1, len(arr)):
    arr[i - 1] = arr[i]
arr[-1] = first

print(f"Rotated array: {arr}")


# 12. Rotate array by k positions (in - place)
arr = [1,2,3,4,5]
k = 2
n = len(arr)

left, right = 0, k - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

left, right = k, n - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

left, right = 0, n - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

print(f"Rotate array in-place: {arr}")


# 13. Find the missing number
arr = [0,1,2,3]
n = len(arr)

expected_sum = n * (n + 1) // 2
actual_sum = 0

for num in arr:
    actual_sum += num

print(f"Missing Num: {expected_sum - actual_sum}")


# 14. Find Duplicate
arr = [1,3,4,2,2]

slow = fast = arr[0]

while True:
    slow = arr[slow]
    fast = arr[arr[fast]]
    if slow == fast:
        break

slow2 = arr[0]
while True:
    slow = arr[slow]
    slow2 = arr[slow]
    if slow2 == slow:
        break
print(f"{slow2}")


# 15. Move negatives to left
arr = [1, -2, 3, -4, 5, -6]
left = 0
n = len(arr)

for right in range(n):
    if arr[right] < 0:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
print(arr)


# 16. Sum of all elements
arr = [2, 4, -1, 5, -3]
total = 0

for num in arr:
    total += num

print(f"Sum of all element: {total}")


# 17. Maximum element
arr = [-4, 2, -7, 5, 1]
max_element = arr[0]

for num in arr:
    if num > max_element:
        max_element = num

print(f"Max element in a array: {max_element}")


# 18. Maximum prefix sum
arr = [2, -1, 3, -5, 4]
max_sum = 0

for num in arr:
    max_sum = max(max_sum, num)

print(f"Max prefix sum: {max_sum}")


# 19. Maximum sum ending at each position
arr = [2, -3, 4, -1, 2]
curr_sum = 0
res = []

for i in range(len(arr)):
    curr_sum = max(arr[i], curr_sum + arr[i])
    arr[i] = curr_sum

print(f"Maximum sum ending at each position: {arr}")


# 20. Maximum Subarray Sum
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

curr_sum = arr[0]
max_sum = arr[0]

for i in range(1, len(arr)):
    curr_sum = max(arr[i], curr_sum + arr[i])
    max_sum = max(max_sum, curr_sum)

print(f"Maximum Subarray sum: {max_sum}")


# 21. Best Maximum Subarray 
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

curr_sum = arr[0]
max_sum = arr[0]

start = best_start = best_end = 0

for i in range(1, len(arr)):
    if arr[i] > curr_sum + arr[i]:
        curr_sum = arr[i]
        start = i 
    else:
         curr_sum += arr[i]

    if curr_sum > max_sum:
        max_sum = curr_sum
        best_start = start
        best_end = i

print(f"Maximum Subarray sum: {max_sum}")
print(f"Best Maximum Subarray: {arr[best_start: best_end + 1]}")


# 22. Maximum Ascending Subarray Sum
arr = [10,20,30,5,10,50]

curr_sum = arr[0]
max_sum = arr[0]

for i in range(1, len(arr)):
    if arr[i] > arr[i - 1]:
        curr_sum += arr[i]
    else:
        curr_sum = arr[i]

    if curr_sum > max_sum:
        max_sum = curr_sum

print(f"Maximum Subarray Sum: {max_sum}")


# 23. Two Sum
arr = [2, 7, 11, 15]
target = 9

nums = {}
for i, num in enumerate(arr):
    diff = target - num
    if diff in nums:
        print(f"Two Sum: {nums[diff], i}")
        break
    else:
        nums[num] = i


# 24. Majority Element
arr = [2, 2, 1, 1, 1, 2, 2]

count = {}
for num in arr:
    count[num] = 1 + count.get(num, 0)

for num, freq in count.items():
    if freq > len(arr) // 2:
        print(f"Majority Element: {num}")
        break


res = count = 0

for num in arr:
    if count == 0:
        res = num
    count += (1 if num == res else -1)

print(f"Majority Element: {res}")


# 25. Merge Sorted Array
arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]
m = 0
n = 0

res = []

while m < len(arr1) and n < len(arr2):
    if arr1[m] < arr2[n]:
        res.append(arr1[m])
        m += 1
    else:
        res.append(arr2[n])
        n += 1
while m < len(arr1):
    res.append(arr1[m])
    m += 1
while n < len(arr2):
    res.append(arr2[n])
    n += 1

print(res)


# 26. Remove Duplicates from a sorted array
arr = [1, 1, 2, 2, 3, 4, 4, 5]
left = 1

for right in range(1 ,len(arr)):
    if arr[right] != arr[right - 1]:
        arr[left] = arr[right]
        left += 1

print(arr[:left])        


# 27. Intersection of two arrays
arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 2, 4, 6]
res = [] 

i, j = 0, 0

while i < len(arr1) and j < len(arr2):
    if arr1[i] == arr2[j]:
        if not res or arr1[i] != res[-1]:
            res.append(arr1[i])
        i += 1
        j += 1
    elif arr1[i] < arr2[j]:
        i += 1
    else:
        j += 1

print(res)


# 28. Pair Sum closest to target
arr = [1, 2, 3, 4, 6, 8, 10]
target = 8

left, right = 0, len(arr) - 1

while left < right:
    if arr[left] + arr[right] == target:
        print(arr[left], arr[right])
        break
    elif arr[left] + arr[right] < target:
        left += 1
    else:
        right -= 1


# 29. Remove specific element in-place
arr = [3, 2, 2, 3, 4, 2]
target = 2
left = 0

for right in range(len(arr)):
    if arr[right] != target:
        arr[left] = arr[right]
        left += 1

print(arr[:left])


# 30. Squares of a Sorted Array
arr = [-7, -3, -1, 4, 8]
res = [0] * len(arr)
left, right, idx = 0, len(arr) - 1, len(arr) - 1

while left <= right:
    if abs(arr[left]) > abs(arr[right]):
        res[idx] = arr[left]**2
        left += 1
    else:
        res[idx] = arr[right]**2
        right -= 1
    idx -= 1

print(res)


# 31. Container with most water
arr = [1,8,6,2,5,4,8,3,7]
res = 0
left, right = 0, len(arr) - 1

while left <= right:
    width = right - left
    height = min(arr[left], arr[right])
    area = width * height

    res = max(res, area)
    if arr[left] <= arr[right]:
        left += 1
    else:
        right -= 1

print(res)


# 32. Move Zeros
arr = [0, 1, 0, 3, 12]
left = 0

for right in range(1, len(arr)):
    if arr[right] != 0:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1

print(arr)

# 33. Find the Duplicate Number
arr = [1, 3, 4, 2, 2]
slow, fast = 0, 0

while True:
    slow = arr[slow]
    fast = arr[arr[fast]]
    if slow == fast:
        break

slow2 = 0
while True:
    slow = arr[slow]
    slow2 = arr[slow2]
    if slow == slow2:
        break

print("Duplicate Number (using fast, slow pointers):", slow2)


# 34. Find the Missing and Repeating Number
arr = [4, 3, 6, 2, 1, 1]
n = len(arr)
missing = 0
duplicate = 0
count = {}

for num in arr:
    count[num] = 1 + count.get(num, 0)

for num in range(1, n + 1):
    if count.get(num, 0) == 0:
        missing = num
    elif count[num] > 1:
        duplicate = num

print(missing, duplicate)


# 35. Majority Element II
arr = [3, 2, 3, 1, 2, 2, 1, 1]
n = len(arr)

count = {}

for num in arr:
    count[num] = 1 + count.get(num, 0)

    if len(count) <= 2:
        continue

    new_count = {}
    for num, c in count.items():
        if c > 1:
            new_count[num] = c - 1
    count = new_count

res = []
for num in count:
    if arr.count(num) > n // 3:
        res.append(num)

print(f"Majority Element (using hashmap): {res}")



def missing_books(borrowed, returned):
    n = len(borrowed)
    received = set(returned)
    missing = []

    for book in range(n):
        if borrowed[book] not in received:
            missing.append(borrowed[book])

    return missing

borrowed = [101, 102, 103, 104, 105]
returned = [102, 104, 105]
print(missing_books(borrowed, returned))


def duplicate_orders(orders):
    order = set()
    for o in orders:
        if o in order:
            return o
        order.add(o)

orders = [12, 45, 23, 45, 12, 67]
print(duplicate_orders(orders))


def available_Seat(n, booked):
    seats = set(booked)

    for seat in range(1, n + 1):
        if seat not in seats:
            return seat

    return -1

n = 6
booked = [1, 2, 4, 6]
print(available_Seat(n, booked))


def unique_customer(customers):
    customer = {}

    for c in customers:
        customer[c] = 1 + customer.get(c, 0)

    for c, freq in customer.items():
        if freq == 1:
            return c

    return -1

customers = [4, 5, 1, 2, 1, 4, 5]
print(unique_customer(customers))


students = [1, 2, 4, 5]
n = 5

actual_sum = sum(students)
expected_sum = (n * (n + 1)) // 2
print(expected_sum - actual_sum)


# 37. Maximum Subarray Average
nums = [1,12,-5,-6,50,3]
k = 4
n = len(nums)
curr_sum = 0

# Build the curr_sum
for num in range(k):
    curr_sum += nums[num]

# Calculate max_avg
max_avg = curr_sum / k

# Build the window from k to n-1
for num in range(k, n):
    curr_sum += nums[num]
    curr_sum -= nums[num - k]

    #Update the max_Avg
    max_avg = max(max_avg, curr_sum / k)

print(max_avg)


# 38. Best Time to Buy and Sell Stock
prices = [7,6,5,4,3,2,1]
n = len(prices)
max_profit = 0
left = 0

for right in range(1, n):
    if prices[right] < prices[left]:
        left = right
    else:
        profit = prices[right] - prices[left]
        max_profit = max(max_profit, profit)
        
print(max_profit)


# 39. Longest Consecutive Sequences
def longestConsecutive(nums) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet:
                length = 1
                while num + length in numSet:
                    length += 1
                longest = max(length, longest)
        return longest

nums = [2,20,4,10,3,4,5]
print(longestConsecutive(nums))

# 40. Subarray Sum Equals K
nums = [1, 2, 3, -2, 5]
k = 5
res = 0
curr_Sum = 0
prefix_index = {0: -1}

for i in range(len(nums)):
    curr_Sum += nums[i]
    needed = curr_Sum - k

    if needed in prefix_index:
        res = max(res, i - prefix_index[needed])

    if curr_sum not in prefix_index:
        prefix_index[curr_Sum] = i

print("result", res)

# 41. Subarray Sum Divisible by K
nums = [4, 5, 0, -2, -3, 1]
k = 5

prefix_sum = {0: 1}
curr_sum = 0
res = 0

for i in range(len(nums)):
    curr_sum += nums[i]
    rem = curr_sum % k
    res += prefix_sum.get(rem, 0)
    prefix_sum[rem] = 1 + prefix_sum.get(rem, 0)

print("Result:", res)

# 42. Best Time to Buy and Sell Stock II
prices = [10,1,5,6,7,1]
max_profit = 0
left = 0

for right in range(1, len(prices)):
    if prices[right] < prices[left]:
        left = right
    else:
        profit = prices[right] - prices[left]
        max_profit = max(max_profit, profit)
print("max profit", max_profit)

