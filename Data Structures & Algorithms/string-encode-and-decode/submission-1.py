class Solution:

    def encode(self, strs: List[str]) -> str:
        #create an array put (lenstr)# before word
        #one pointer at hash one at next letter
        #slice section to string then list
        res=''
        for string in strs:
            res+=(str(len(string))+'#')
            res+=(string)
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j=i
            while s[j] != '#':
                j=j+1
            strLen = int(s[i:j])
            currStr=s[j+1:j+strLen+1]
            res.append(currStr)
            j = j+strLen+1
            i = j
        return res

