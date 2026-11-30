class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        #prefix and suffix


        prefix = 1
        res = [0] * len(nums)

        for n in range(len(nums)):
            res[n] = prefix
            prefix *= nums[n]

        suffix = 1

        for n in range(len(nums)-1, -1, -1):
            res[n] *=suffix
            suffix *= nums[n]

        return res
            
        

        