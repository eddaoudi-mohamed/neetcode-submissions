class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        resulta = sorted(nums) 
        for i in range(len(nums) - 1) : 
            if (resulta[i] == resulta[i+1]) : 
                return True
        return False