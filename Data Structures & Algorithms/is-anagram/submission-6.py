class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        '''
        s_sorted = "".join(sorted(s))
        s = s_sorted
        t_sorted = "".join(sorted(t))
        t = t_sorted

        if(s == t):
            return True
        else:
            return False
        '''
        if len(s) != len(t):
            return False

        s_dict = {}
        t_dict = {}

        for i in range(len(s)):
            s_dict[s[i]] = 1 + s_dict.get(s[i], 0)
            t_dict[t[i]] = 1+ t_dict.get(t[i],0)
        
        for key in s_dict:
            if s_dict[key] != t_dict.get(key,0):
                return False
        
        return True

                
