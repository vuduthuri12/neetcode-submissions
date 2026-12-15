class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:   
        if len(nums) == 0:
            return 0
        nums.sort()
        ans = 1
        ctn = 1
        for i in range(len(nums)-1):
            if nums[i]+1 == nums[i+1]:
                ctn+=1

                ans = max(ctn,ans)
            elif nums[i] == nums[i+1]:
                continue

            else:
                ctn = 1

        return ans

