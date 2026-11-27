class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #build bucket 2d list
        #build dictionary to seperate count
        #input->dict->bucket->res

        buckets =[[]for i in range(len(nums)+1)]

        count = {}

        for i in nums: #could use buckets instead
            count[i] = 1 + count.get(i,0)
        
        for i,n in count.items():
            buckets[n].append(i)
        
        res=[]
        
        for i in range(len(buckets)-1,-1,-1):
            for num in buckets[i]:
                res.append(num)
                if k<=len(res):
                    return res