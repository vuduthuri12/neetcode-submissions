class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        for val in nums:
            if val not in dic:
                dic[val] = 1
            else:
                dic[val]+=1

        for key, val in dic.items():
            if val > 1:
                return True

        return False