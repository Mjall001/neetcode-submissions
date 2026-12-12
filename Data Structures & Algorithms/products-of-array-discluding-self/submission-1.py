class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #prevFix
        #postfix

        prevFix = 1
        res=[1]*len(nums)

        for i in range(len(nums)):
            res[i]*=prevFix
            prevFix *=nums[i]

        postFix = 1

        for i in range(len(nums)-1,-1,-1):
            res[i]*=postFix
            postFix *=nums[i]

        return res