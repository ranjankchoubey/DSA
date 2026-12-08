class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        n = len(nums)

        hash = {}
        for i in range(n):
            if nums[i] not in hash:
                hash[nums[i]] = 1
            else:
                return True
        return False

        