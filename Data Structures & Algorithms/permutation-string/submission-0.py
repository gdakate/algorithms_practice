class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        count = {}
        s1dic = {}
        
        #for i in s1:
        #    s1dic[i] = s1dic.get(i,0)+1
        s1dic = Counter(s1)

        #for i in range(len(s1)):
        #    count[s2[i]] = count.get(s2[i],0)+1
        count = Counter(s2[:len(s1)])


        if s1dic == count:
            return True

        for right in range(len(s1),len(s2)):
            count[s2[right]] = count.get(s2[right],0)+1

            count[s2[left]] -= 1 # 하나 빼기
            if count[s2[left]] == 0:
                del count[s2[left]] #없다면 지우기
            left += 1

            if s1dic == count:
                return True
            
        
        return False

            