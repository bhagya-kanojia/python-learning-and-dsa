# Add LeetCode 349 intersection of two arrays using hashing


class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        ans = set()
        nums2 = set(nums2)

        for i in nums1:
            if i in nums2 :
                ans.add(i)

        return list(ans)


num1 = [4, 9, 5]
num2 = [9, 4, 9, 8, 4]
out = Solution()
print(out.intersection(num1, num2))