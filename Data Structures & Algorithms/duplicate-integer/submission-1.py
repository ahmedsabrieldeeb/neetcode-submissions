class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tempSet = set()
        for i in range(len(nums)):
            if nums[i] not in tempSet:
                tempSet.add(nums[i])
        return len(tempSet) != len(nums)