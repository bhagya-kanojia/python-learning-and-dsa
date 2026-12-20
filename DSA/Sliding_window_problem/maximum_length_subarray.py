# Add maximum length subarray using variable size sliding window

numbers = [5, 6, 7]
target = 4
# numbers = [1, 2, 1, 0, 1, 1, 0]
# target = 4

start = 0
end = 0
sm = 0
count = 0



while (True):
    if sm > target :
        sm = sm - numbers[start]
        start +=1

    elif end < len(numbers) :
        sm = sm + numbers[end]
        if count < end-start:
            count = end - start
        end += 1
        

    else:
        break

print(count)
    