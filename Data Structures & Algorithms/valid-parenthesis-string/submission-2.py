class Solution:
    def checkValidString(self, s: str) -> bool:
        # do the stack version but when a star is encountered, make a decision tree where the star is treated as either left, right, or empty.
        # if floating right or left parentheses at the end then return False, otherwise return True
        left = []
        star = []
        for i in range(len(s)):
            if s[i] == "(":
                left.append(i)
            elif s[i] == "*":
                star.append(i)
            else: # right parentheses case.
                # first try to pop left parentheses. If there is none, we dip into our star budget for left parentheses.
                if len(left) != 0:
                    left.pop()
                elif len(star) != 0:
                   star.pop()
                else:
                    return False
                
        # use reamining stars for remaining left parentheses or empty strings. 
        while len(left) != 0:
            if len(star) == 0:
                return False
            i = star.pop()
            if i < left.pop(): # if star comes before left parentheses it cannot be a right parentheses
                return False
        return True
                