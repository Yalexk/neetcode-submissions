class Solution:
    def checkValidString(self, s: str) -> bool:
        b_stack = []
        star_stack = []
        for i in range(len(s)):
            c = s[i]
            if c == '(':
                b_stack.append(i)
            elif c == '*':
                star_stack.append(i)
            elif c == ')':
                if b_stack:
                    b_stack.pop()
                elif star_stack:
                    star_stack.pop()
                else:
                    return False
        
        if len(b_stack) > len(star_stack):
            return False

        while b_stack:
            b = b_stack.pop()
            star = star_stack.pop()

            if b > star:
                return False
        
        return True
                
                
        
