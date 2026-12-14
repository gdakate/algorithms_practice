class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 왼은 첨부터 오는 끝부터 
        left =0
        right = len(numbers)-1

        while left<right:
            num = target - numbers[left]
            if num<numbers[right] : 
                right -=1
            elif num>numbers[right]:
                left +=1
            else:
                return[left +1,right +1]