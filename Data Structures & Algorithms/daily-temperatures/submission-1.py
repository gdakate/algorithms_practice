class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # 일단 다 temp stack에 넣기 
        # 
        output =[0]*len(temperatures) # 못찾으면 0
        stack = [] # 기다린 날짜 기입
        count =0

        for i in range(len(temperatures)):
            while stack and temperatures[i]>temperatures[stack[-1]]:
                # 오늘이 대기 가장 윗 애보다 따듯할때만
                j = stack.pop()
                output[j]= i-j
            stack.append(i)

        return output            
