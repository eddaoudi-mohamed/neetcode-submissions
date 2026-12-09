class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        resulta = []
        for i in range(len(nums)) : 
            if nums[i] not in hash : 
                hash[nums[i]] = 1
            else : 
                hash[nums[i]] += 1
        bucket  = [[] for _ in range(len(nums)+1)]
        for key ,value in hash.items() : 
            bucket[value].append(key)
        for i in range(len(bucket) - 1 , 0  ,-1) : 
            for num in bucket[i] : 
                resulta.append(num)
                if len(resulta) ==  k : 
                    break
            if len(resulta) ==  k :
                break
        return resulta
        