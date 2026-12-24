# Add LeetCode 167 two sum II using two pointers
class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left = 0
        right = len(numbers)-1

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left+1,right+1]
            elif numbers[left]+numbers[right] > target :
                right -= 1
            elif numbers[left] +numbers[right] < target:
                left +=1
        return 0

out = Solution()
numbers = [2,3,4]
target = 6
print(out.twoSum(numbers, target))