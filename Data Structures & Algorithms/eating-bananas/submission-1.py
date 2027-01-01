class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k: 1시간에 몇개의 바나나 먹을지
        
        left,right = 1,max(piles)
        outp =0
        while left <= right :
            mid = (left+right)//2
            totalh = 0
            for i in piles:
                totalh+=math.ceil(i/mid)
            if totalh<=h: # v를 더줄여보기 -> mid h -> left = mid
                outp = mid
                right = mid-1
            else:
                left = mid+1
        return outp

            

