class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #buckets
        #dictionary

        freq={}
        buckets = [[]for i in range(len(nums)+1)]

        for i in nums:
            freq[i]= 1+freq.get(i,0)

        for i,n in freq.items():
            buckets[n].append(i)

        res=[]

        for i in range(len(buckets)-1,-1,-1):
            for num in buckets[i]:
                if k>len(res):
                    res.append(num)

        return res
