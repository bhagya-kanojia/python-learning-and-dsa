# Add maximum average subarray using sliding window

numbers = [1, 12, -5, -6, 50, 3]
k = 4
windows_sum = 0
 

for i in range(k):
    windows_sum += numbers[i]
max_sum = windows_sum

for i in range(k, len(numbers)):
    windows_sum = windows_sum - numbers[i-k] + numbers[i]
    if windows_sum > max_sum:
        max_sum = windows_sum

avg = max_sum/k
print(avg)