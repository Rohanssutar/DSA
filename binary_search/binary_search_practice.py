# 1. Binary Search
arr = [1, 3, 5, 7, 9, 11]
target = 7
n = len(arr)

left, right = 0, n - 1
while left <= right:
    mid = left + ((right - left) // 2)

    if arr[mid] == target:
        print(mid)
        break
    elif arr[mid] > target:
        right = mid - 1
    else:
        left = mid + 1

# 2. First Occurrence
arr = [1, 2, 2, 2, 3, 4, 5]
target = 2
n = len(arr)

left, right = 0, n - 1
while left < right:
    mid = (left + right) // 2

    if arr[mid] == target:
        right = mid
    else:
        left = mid + 1

print(left)

# 3. Last Occurrence
arr = [1, 2, 2, 2, 3, 4, 5]
target = 2
n = len(arr)

left, right = 0, n - 1
while left < right:
    mid = (left + right) // 2

    if arr[mid] == target:
        left = mid
    else:
        right = mid - 1

print(left)


# 4. Lower Bound
arr = [1, 2, 4, 4, 6, 8, 10]
target = 5
n = len(arr)

left, right = 0, n - 1

while left < right:
    mid = left + ((right - left) // 2)

    if arr[mid] >= target:
        right = mid
    else:
        left = mid + 1
print(left)

# 5. Upper Bound
arr = [1, 2, 4, 4, 6, 8, 10]
target = 4
n = len(arr)

left, right = 0, n
while left < right:
    mid = left + ((right- left) // 2)

    if arr[mid] > target:
        right = mid
    else:
        left = mid + 1

print(left)


# 6. Search in rotated sorted array
arr = [4, 5, 6, 7, 0, 1, 2]
target = 0
n = len(arr)

left, right = 0 , n - 1
while left <= right:
    mid = left + ((right - left) // 2)

    if arr[mid] == target:
        print(mid)
        break

    if arr[mid] >= arr[left]:
        if target >= arr[left] and target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if target <= arr[right] and target > arr[mid]:
            left = mid + 1
        else:
            right = mid - 1


# 7. Find min in rotated sorted array
arr = [4, 5, 6, 7, 0, 1, 2]
n = len(arr)
left, right = 0, n - 1

while left < right:
    if arr[left] < arr[right]:
        print(arr[left])
        break
    
    mid = left + ((right - left) // 2)

    if arr[mid] > arr[right]:
        left = mid + 1
    else:
        right = mid


# 8. Find the peak
arr = [1, 2, 3, 1]
n = len(arr)
left, right = 0, n - 1

while left < right:
    mid = left + ((right - left) // 2)

    if arr[mid] < arr[mid + 1]:
        left = mid + 1
    else:
        right = mid

print(arr[left])


# 9. Koko Eating Bananas
piles = [3, 6, 7, 11]
h = 8
left = 1
right = max(piles)

while left <= right:
    mid = left + ((right - left) // 2)

    hours = 0
    for pile in piles:
        hours += (pile + mid - 1) // mid

    if hours <= h:
        right = mid - 1
    else:
        left = mid + 1
print(left)