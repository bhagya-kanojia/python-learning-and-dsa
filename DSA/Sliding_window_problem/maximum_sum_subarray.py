# Add maximum sum subarray using sliding window

numbers = [2, 1, 5, 1, 3, 2]
k = 3
windows_sum = 0
 

for i in range(k):
    windows_sum += numbers[i]
max_sum = windows_sum

for i in range(k, len(numbers)):
    windows_sum = windows_sum - numbers[i-k] +numbers[i] 
    if windows_sum > max_sum:
        max_sum = windows_sum

print(max_sum)