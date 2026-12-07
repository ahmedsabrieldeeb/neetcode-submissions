class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        current_found = 0
        max_found = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                current_found += 1
                if current_found > max_found:
                    max_found = current_found
            else:
                current_found = 0
        
        return max_found
            