# Add LeetCode 125 valid palindrome using two pointers

class Solution(object):
    def isPalindrome(self, a):
        """
        :type s: str
        :rtype: bool
        """
        a = a.lower()
        left = 0
        right =  len(a)-1

        while(left<right):
            if a[left].isalnum() == True and a[right].isalnum() == True:
                if a[left] != a[right]:
                    return False
                else:
                    left += 1
                    right -=1
            elif a[left].isalnum() == False or a[right].isalnum() == False:
                if a[right].isalnum() == False:
                    right -=1
                else:
                    left +=1
            else:
                left += 1
                right -=1

        return True

s = "A man, a plan, a canal: Panama"
out = Solution()
print(out.isPalindrome(s))