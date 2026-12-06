class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers)-1

        while left<right:
            num = target-numbers[left]
            if num<numbers[right]: # target<left + right
                right -=1
            elif num> numbers[right]:
                left +=1
            elif num == numbers[right]:
                return[left+1, right+1]
        return False
            
