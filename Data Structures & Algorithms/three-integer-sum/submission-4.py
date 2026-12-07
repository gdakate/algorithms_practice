class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 내 수 제외하고 다른 애들로 
        num = sorted(nums)
        output =[]
        for i in range(len(nums)):
            left= i+1
            right = len(nums)-1
            
            while left< right:
                sumlr = num[left]+num[right]
                if sumlr == -num[i]:
                    if [num[left],num[right],num[i]] not in output:
                        output.append([num[left],num[right],num[i]])
                    left+=1
                    right -=1
                elif sumlr < -num[i]:
                    left +=1
                else :
                    right -=1
        return output

