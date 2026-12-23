# Add LeetCode 121 stock profit solution using single traversal

class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit =0
        low = 0

        for i in range(len(prices)):
            if prices[low]>prices[i]:
                low = i
            
            if low< i:
                if profit < prices[i]-prices[low]:
                    profit = prices[i]-prices[low]
        
        return profit
        

pric=[7,1,5,3,6,4]

a = Solution()
print(a.maxProfit(pric))