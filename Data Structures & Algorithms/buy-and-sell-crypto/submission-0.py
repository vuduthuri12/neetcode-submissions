class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = float('inf')
        maxi = float('-inf')
        for i in range(len(prices)):
            mini = min(prices[i],mini)
            maxi = max(prices[i]-mini,maxi)

        return maxi

