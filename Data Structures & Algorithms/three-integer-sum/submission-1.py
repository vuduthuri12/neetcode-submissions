class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        s1 = set()
        for i in range(len(nums)):
            s = set()
            for j in range(i+1,len(nums)):
                third = -(nums[i]+nums[j])
               
                if third in s:
                    temp = tuple(sorted([nums[i],nums[j],third]))
                    s1.add(temp)
                s.add(nums[j])

        return [list(x) for x in s1]
        