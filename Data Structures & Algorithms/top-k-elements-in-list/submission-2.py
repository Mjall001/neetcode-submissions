class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #dict,2darray

        freq={}

        buckets =[[]for i in range(len(nums)+1)]

        for i in nums:
            freq[i] = 1+ freq.get(i,0)

        for key,count in freq.items():
            buckets[count].append(key)
        
        res=[]

        for i in range(len(buckets)-1,0,-1):
            for j in buckets[i]:
                res.append(j)
            if len(res)>=k:
                return res
