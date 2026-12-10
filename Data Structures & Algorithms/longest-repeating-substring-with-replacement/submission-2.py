class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #슬라이딩윈도우로 ... 
        left =0
        right =1
        count = {}
        maxlen =0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            while (right -left+1) - max(count.values()) > k:
                count[s[left]]-=1
                left +=1
            maxlen = max(maxlen, right-left+1)
        return maxlen

        

                