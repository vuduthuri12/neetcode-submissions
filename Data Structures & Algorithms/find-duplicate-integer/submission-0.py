class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dic = {}
        for i in range(len(nums)):
            val = nums[i]
            dic[val] = dic.get(val,0)+1
        for key,val in dic.items():
            if val > 1:
                return key
