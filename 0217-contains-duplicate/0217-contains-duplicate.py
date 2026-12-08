class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        """ Approach1: Using Hash Map
            Time : O(n)
            Space: O(n)
        """

        # n = len(nums)
        # hash = {}
        # for i in range(n):
        #     if nums[i] not in hash:
        #         hash[nums[i]] = 1
        #     else:
        #         return True
        # return False

        """Approach2: Using python in-built set
            Time : 
            Space : 
        """
        return len(nums)!=len(set(nums))

        