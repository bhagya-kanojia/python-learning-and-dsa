# # LeetCode 219 - Contains Duplicate II
# Approach: Hash Map (Last Seen Index)

nums = [1, 2, 3, 1]
k = 3
ck = False
ans = {}


for i in range(len(nums)):
    if nums[i] not in ans :
        ans[nums[i]]=i
    else:
        if abs(ans[nums[i]] -i) <= k:
            ck = True
            break
        else:
            ck = False
            ans[nums[i]]= i
print(ck)
        

