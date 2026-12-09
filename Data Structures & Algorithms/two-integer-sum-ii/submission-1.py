class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        match ={}

        for i,n in enumerate(numbers):
            other=target-n
            if n in match:
                return [match[n]+1,i+1]
            match[other] = i
