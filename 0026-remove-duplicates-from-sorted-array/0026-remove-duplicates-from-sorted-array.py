class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0
        dupli=1
        for i in range(1,len(nums)):
            if nums[i]!=nums[dupli-1]:
                nums[dupli]=nums[i]
                dupli+=1
        return dupli

        