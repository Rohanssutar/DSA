## Arrays

# 1. Find the largest number in an array
nums = [-5, -2, -10, -1]

def largest_num(arr):
    if not arr:
        return None
    
    largest = arr[0]

    for num in arr:
        if num > largest:
            largest = num
    return largest
print(f"Largest number in array: {largest_num(nums)}")

# 2. Check if an array is sorted
nums = [1, 3, 2, 4]

def is_sorted(arr):
    if not arr:
        return True

    for i in range(len(arr)-1):
        if arr[i] > arr[i+1]:
            return False
    return True
print(f"Is the array sorted? {is_sorted(nums)}")

# 3. Find the second-largest distinct element in an array
nums = [-5, -2, -10, -1]

def second_largest(arr):
    largest = second_largest = float('-inf')

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num

    return second_largest if second_largest != float('-inf') else None
print(f"Second largest number in array: {second_largest(nums)}")

# 4. Remove duplicates from a sorted array
nums = [0, 0, 1, 1, 2, 2, 3]

def remove_duplicates(arr):
    if not arr:
        return 0
    
    left = 0

    for right in range(1, len(arr)):
        if arr[right] != arr[left]:
            left += 1
            arr[left] = arr[right]

    return left + 1
print(f"Removed duplicates. New length: {remove_duplicates(nums)}")

# 5. Move Zeros
nums = [0,1,0,3,12]

def move_zeros(arr):
    left = 0

    for right in range(len(arr)):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
    return arr
print(f"Array after moving zeros: {move_zeros(nums)}")

# 6. Find the missing number
nums = [3, 0 , 1]

def missing_number(arr):
    n = len(arr)
    expected_Sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_Sum - actual_sum
print(f"Missing number in array: {missing_number(nums)}") 

# 7. Two Sum
nums = [2, 7, 11, 15]
target = 9

def two_Sum(arr, target):
    hashmap = {}
    for idx, num in enumerate(arr):
        diff = target - num
        if diff in hashmap:
            return [hashmap[diff],idx]    
        hashmap[num] = idx
    return []
print(f"Indices of the two numbers that add up to {target}: {two_Sum(nums, target)}")

# 8. Best Time to Buy and Sell Stock
prices = [7,1,5,3,6,4]

def max_profit(prices):
    max_profit = 0
    left = 0

    for right in range(1, len(prices)):
        if prices[right] < prices[left]:
            left = right
        else:
            profit = prices[right] - prices[left]
            max_profit = max(max_profit, profit)
    return max_profit
print(f"Maximum profit from stock prices: {max_profit(prices)}")

# 9. Count the number of even numbers
nums = [1,2,3,4,5,6,7,8]
even = 0

for num in nums:
    if num % 2 == 0:
        even += 1
print(f"Count of even numbers in array: {even}")

# 10. Find the third largest number in an array
nums = [10, 5, 8, 20, 15]

def third_largest(arr):
    first = second = third = float('-inf')

    for num in arr:
        if num > first:
            third = second
            second = first
            first = num
        elif num > second and num != first:
            third = second
            second = num
        elif num > third and num != second and num != first:
            third = num
    return third if third != float('-inf') else None
print(f"Third largest number in array: {third_largest(nums)}")

# 11. Find the sum of all elements in an array
nums = [1, 2, 3, 4, 5]
total = sum(num for num in nums)
print(f"Sum of all elements in array: {total}")

# 12. Find the smallest number in an array
nums = [-5, -2, -10, -1]

def smallest_num(arr):
    smallest = float('inf')

    for num in arr:
        if num < smallest:
            smallest = num
    return smallest
print(f"Smallest number in array: {smallest_num(nums)}")

# 13. Reverse an array
nums = [1,2,3,4,5]

def reverse_array(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
print(f"Reversed array: {reverse_array(nums)}")

# 14. Find the frequency of each element in an array
nums = [1,2,2,3,1,4,2]

def frequency_Count(arr):
    freq = {}
    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    return freq
print(f"Frequency of each element in array: {frequency_Count(nums)}")

# 15. Find the difference between the largest and smallest number in an array
nums = [-10, -5, -20, 0]

def difference_largest_smallest(arr):
    if not arr:
        return None
    
    max_num = min_num = arr[0]
    for num in arr:
        if num > max_num:
            max_num = num
        elif num < min_num:
            min_num = num
    return max_num - min_num
print(f"Difference between largest and smallest number: {difference_largest_smallest(nums)}")

# 16. Count positive, negative, and zero elements in an array
nums = [1, -2, 0, 4, -5, 0, 7]

def pos_neg_zero(arr):
  positives = negatives = zeros = 0
  
  for num in arr:
    if num > 0:
      positives += 1
    elif num < 0:
      negatives += 1
    else:
      zeros += 1
  return f"Positive: {positives}\nNegatives: {negatives}\nZeros: {zeros}"

print(pos_neg_zero(nums))

# 17. Find the first repeating element in an array
nums = [10, 5, 3, 4, 3, 5, 6]

def repeating_element(arr):
  num_set = set()

  for num in arr:
    if num in num_set:
      return num
    else:
      num_set.add(num)
print(f"First repeating element in array: {repeating_element(nums)}")

# 18. Find the first non-repeating element in an array
nums = [4, 5, 1, 2, 1, 4, 5]

def non_repeating_element(arr):
    num_set = {}
    for num in range(len(arr)):
        if arr[num] not in num_set:
            num_set[arr[num]] = 1
        else:
          num_set[arr[num]] += 1
  
    for freq,num in num_set.items():
        if freq == 1:
            return num
print(f"First non-repeating element in an array: {non_repeating_element(nums)}")

# 19. Find an element in an array
nums = [10, 20, 30, 40, 50]
target = 30

def find_element(arr, target):
    for num in arr:
        if num == target:
            return True
    return False
print(f"Element {target} found: {find_element(nums, target)}")

# 20. Find the index of a given element in an array
nums = [10, 20, 30, 40, 50]
target = 30

def target_index(arr):
    for num in range(len(arr)):
        if arr[num] == target:
            return num
    return -1  
print(f"Index of {target} is: {target_index(nums)}")

# 21. Count how many times a target element appears in an array
nums = [1, 2, 3, 2, 4, 2, 5]
target = 2

def count_freq(arr, target):
    count = 0
    for num in arr:
        if num == target:
            count += 1
    return count
print(f"Frequency of {target} is: {count_freq(nums, target)}")

# 22. Check if an array is a palindrome
nums = [1, 2, 3, 4, 5]

def is_palindrome(arr):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        if arr[left] != arr[right]:
            return False
        else:
            left += 1
            right -= 1
    return True
print(f"Is the array a palindrome? {is_palindrome(nums)}")

# 23. Find the sum of positive numbers in an array
nums = [1, -2, 3, -4, 5, 0]

def positive_sum(arr):
    total = 0
    for num in arr:
        if num > 0:
            total += num
    return total
print(f"Sum of positive numbers in an array: {positive_sum(nums)}")

# 24. Find the sum of elements at even indices
nums = [10, 20, 30, 40, 50, 60]

def even_indices_sum(arr):
    total = 0
    for num in range(len(arr)):
        if num % 2 == 0:
            total += arr[num]
    return total
print(f"Sum of elements at even indices: {even_indices_sum(nums)}")

# 25. Find the largest even number in an array
nums = [3, 8, 12, 5, 20, 7]

def largest_even_num(arr):
    largest_even = float('-inf')
    
    for num in arr:
        if num % 2 == 0 and num > largest_even:
            largest_even = num
    return largest_even if largest_even != float('-inf') else None
print(f"Largest even number in the array: {largest_even_num(nums)}")

# 26. Find the smallest odd number in an array
nums = [-7, -3, 1, 5]

def smallest_odd_num(arr):
    smallest_odd = float('inf')
    
    for num in arr:
        if num % 2 != 0 and num < smallest_odd:
            smallest_odd = num
    return smallest_odd if smallest_odd != float('inf') else None
print(f"Smallest odd number in the array: {smallest_odd_num(nums)}")

# 27. Find the difference between the sum of even and odd elements
nums = [2, 4, 6]

def even_odd_diff(arr):
    even_sum = odd_sum = 0
    for num in arr:
        if num % 2 == 0:
            even_sum += num
        else:
            odd_sum += num
    return even_sum - odd_sum
print(f"Difference between sum of even and odd elements: {even_odd_diff(nums)}")

# 28. Find all elements greater than a given target
nums = [10, 5, 20, 8, 15]
target = 10

def greater_elements(arr, target):
    res = []

    for num in arr:
        if num > target:
            res.append(num)
    return res
print(f"Greater elements than target in array: {greater_elements(nums, target)}")

# 29. Replace all negative numbers with zero
nums = [1, 2, 3, 4]

def replace_with_zeros(arr):
    for idx in range(len(arr)):
        if arr[idx] < 0:
            arr[idx] = 0
    return arr
print(f"Array after replacing negatives with zeros: {replace_with_zeros(nums)}")

# 30. Find the average of all elements in an array
nums = [10, 20, 30, 40, 50]

def average(arr):
    total = 0

    for num in arr:
        total += num
    average = total / len(arr) if arr else 0
    return average
print(f"Average of all elements in array: {average(nums)}")

# 31. Find the second occurrence of a target element
nums = [5, 2, 8, 5, 3, 5]
target = 5

def second_occurence(arr):
    count = 0
    
    for idx in range(len(arr)):
        if arr[idx] == target:
            count += 1
            if count == 2:
                return idx
    return -1
print(f"Second occurrence of a target element: {second_occurence(nums)}")

# 32. Find the difference between adjacent elements
nums = [2, 8, 4]

def adjacent_diff(arr):
    res = []
    left = 0
    
    for right in range(1, len(arr)):
        diff = abs(arr[left] - arr[right])
        res.append(diff)
        left += 1
    return res
print(f"Difference between adjacent elements: {adjacent_diff(nums)}")

# 33. Find the index of the largest element in an array
nums = [10, 5, 20, 8, 15]

def largest_idx(arr):
    largest_idx = 0
    
    for idx in range(len(arr)):
        if arr[idx] > arr[largest_idx]:
            largest_idx = idx
    return largest_idx
print(f"Index of the largest element in an array: {largest_idx(nums)}")

# 34. Find the index of the smallest element in an array
nums = [10, 5, 20, 8, 15]

def smallest_idx(arr):
    smallest_idx = 0
    
    for idx in range(len(arr)):
        if arr[idx] < arr[smallest_idx]:
            smallest_idx = idx
    return smallest_idx
print(f"Index of the smallest element in an array: {smallest_idx(nums)}")

# 35. Separate even and odd numbers into two arrays
nums = [1, 2, 3, 4, 5, 6, 7, 8]

def even_odd_array(arr):
    even = []
    odd = []
    for num in arr:
        if num % 2 == 0:
            even.append(num)
        else:
            odd.append(num)
    return f"Even: {even}\nOdd: {odd}"
print(f"Separate even and odd numbers into two arrays: \n{even_odd_array(nums)}")

# 36. Contains Duplicate
nums = [1, 2, 3, 1]

def contains_duplicate(arr):
    num_set = set()

    for num in arr:
        if num in num_set:
            return True
        num_set.add(num)
    return False
print(f"Is there any duplicate in array? {contains_duplicate(nums)}")

# 37. Intersection of Two Arrays
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]

def intersection(arr1, arr2):
    res = []
    
    for num in arr2:
        if num in arr1:
            if num in res:
                continue
            res.append(num)
    return res
print(f"Intersection of two arrays: {intersection(nums1, nums2)}")

# 38. 