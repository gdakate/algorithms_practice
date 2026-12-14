class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num = []
        for i in tokens:
            if i=='+': 
                num1 = num.pop()
                num2 = num.pop()
                num.append(int(num1+num2))
            elif i=='-':
                num1 = num.pop()
                num2 = num.pop()
                num.append(int(num2-num1))
            elif i=='/':
                num1 = num.pop()
                num2 = num.pop()
                num.append(int(num2/num1))
            elif i=='*':
                num1 = num.pop()
                num2 = num.pop()
                num.append(int(num1*num2))
            else :
                num.append(int(i))
        return num.pop()
                
