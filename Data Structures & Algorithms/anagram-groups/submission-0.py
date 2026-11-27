class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #freqdict count:string
        #O(n)
    
        freq=defaultdict(list)

        for s in strs:
            alphaCount =[0]*26
            for c in s:
                alphaCount[ord(c)-ord('a')] +=1

            freq[tuple(alphaCount)].append(s)

        return(list(freq.values()))