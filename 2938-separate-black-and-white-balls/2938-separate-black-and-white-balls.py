class Solution:
    def minimumSteps(self, s: str) -> int:
        zero_cross = 0
        one_cross = 0
        
        cur_zero = 0
        cur_one = 0
        
        for i in range(len(s)):
            if s[i] == '1':
                cur_one += 1
            else:
                one_cross += cur_one
        
        return one_cross
        

        