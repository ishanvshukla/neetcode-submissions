class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # store a prefix and postfix product in the array
        # [1,2,4,6] -> [1,1,2,8]
        # [1,2,4,6] -> [48,24,6,1]
        # this has the products before and after the current element so just multiplying them together gives the answer
        prefix = [1] * len(nums)
        prefix_product = 1
        for i in range(len(nums)):
            prefix[i] = prefix_product
            prefix_product *= nums[i]
        postfix_product = 1
        for j in range(len(nums) - 1, -1, -1):
            prefix[j] *= postfix_product
            postfix_product *= nums[j]
        return prefix