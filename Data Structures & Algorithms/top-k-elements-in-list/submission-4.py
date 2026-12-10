class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq={}
        buckets=[[]for i in range(len(nums)+1)]

        for i in nums:
            freq[i]= 1 + freq.get(i,0)
        
        for value,count in freq.items():
            buckets[count].append(value)

        res=[]

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                res.append(num)
                if k<=len(res):
                    return res
        