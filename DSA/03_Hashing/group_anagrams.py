# Add LeetCode 49 - Group Anagrams using Sorting and Hash Map

class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        lis = {}

        for i in range(len(strs)):
            key = tuple(sorted(strs[i]))
            if key not in lis:
                lis[key] = []

            lis[key].append(strs[i])


        ans = []
        for i in lis:
            ans.append(lis[i])
        return ans

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
out = Solution()
print(out.groupAnagrams(strs))

