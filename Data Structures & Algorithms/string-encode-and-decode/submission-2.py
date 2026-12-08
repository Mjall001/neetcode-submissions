class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for string in strs:
            res.append(str(len(string))+'#'+str(string))
        return ''.join(res)
    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            j=i
            while s[j] != '#':
                j+=1
            currNum=int(s[i:j])
            i = j + 1
            j = j + currNum + 1
            currStr = str(s[i:j])
            res.append(currStr)
            i=j
        return res
