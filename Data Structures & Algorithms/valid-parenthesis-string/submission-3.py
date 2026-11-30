class Solution:
    def checkValidString(self, s: str) -> bool:
        left = []
        star = []
        for i in range(len(s)):
            if s[i] == "(":
                left.append(i)
            elif s[i] == "*":
                star.append(i)
            else: # right parentheses case.
                # first try to pop left parentheses. If there is none, we dip into our star budget and treat them as left parentheses.
                if len(left) != 0:
                    left.pop()
                elif len(star) != 0:
                   star.pop()
                else:
                    return False
                
        # if we have leftover left parentheses, use reamining stars for remaining left parentheses or empty strings. 
        while len(left) != 0:
            if len(star) == 0: # we ran out of star budget to use as right parentheses.
                return False
            i = star.pop()
            if i < left.pop(): # if star comes before left parentheses it cannot be used as a right parentheses.
                return False
        return True
                