nums = [1, 4, 2, 10, 23, 3, 1, 0, 5]
k = 3
window_sum = 0

for i in range(k):
    window_sum += nums[i]
largest = window_sum

for right in range(k, len(nums)):
    left = right - k
    window_sum -= nums[left]
    window_sum += nums[right]
    largest = max(largest, window_sum)
print(largest)