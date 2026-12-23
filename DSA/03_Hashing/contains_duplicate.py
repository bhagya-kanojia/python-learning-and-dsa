# Add LeetCode 217 – Contains Duplicate solution using single traversal


class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        dup = set()
        for i in nums:
            if i not in dup:
                dup.add(i)
            else:
                return(True)

        return False


num = [1,2,3,1]
a = Solution()
print(a.containsDuplicate(num))
