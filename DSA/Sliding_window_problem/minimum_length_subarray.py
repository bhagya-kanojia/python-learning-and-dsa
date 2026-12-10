# Add minimum length subarray using variable size sliding window

numbers = [2, 3, 1, 2, 4, 3]
target = 7

start = 0
window_sum = 0
min_len =len(numbers)
end = 3

for i in range(end):
    window_sum += numbers[i]

while True:
    if window_sum >= 7:
        min_len = end- start
        window_sum -= numbers[start]
        start += 1
    elif end < len(numbers):
        window_sum += numbers[end]
        end +=1
    else:
        break
print(min_len)