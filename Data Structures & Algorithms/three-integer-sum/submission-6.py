#중복제거 죽어라
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        num = sorted(nums)
        output =[]
        for i in range(len(nums)):
            if i>0 and num[i]==num[i-1]:
                continue
            left = i+1
            right = len(nums)-1
            while left<right:
                cal = num[left]+num[right]
                if num[i]> -cal: # 2,1,0,-1 2>-(1-1)
                    right -=1
                elif num[i]< -cal:
                    left +=1
                else :
                    output.append([num[left],num[right],num[i]])
                    left +=1
                    right -=1
                    while left<right and num[left]==num[left-1]:
                        left+=1
        return output

