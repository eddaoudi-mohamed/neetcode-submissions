class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hasht = {}
        for i  in range(len(nums)): 
            d = target - nums[i]
            if nums[i]  in hasht : 
                return [hasht[nums[i]] , i]
            else : 
                hasht[d] = i 