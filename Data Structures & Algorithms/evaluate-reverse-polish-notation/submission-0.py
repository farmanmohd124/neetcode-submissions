class Solution:

    def helper(self,f,s,c) -> int:
        if c=="+":
            return f+s
        elif c=="-":
            return f-s
        elif c=="*":
            return f*s
        else:
            return int(f/s)           

    def evalRPN(self, tokens: List[str]) -> int:
        stack =[]
        for tk in tokens:
            if tk not in "+-*/":
                stack.append(int(tk))
            else:
                second = stack.pop()
                first = stack.pop()
                result = self.helper(first,second,tk) 
                stack.append(result)
        return stack[-1]


