class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_sorted = "".join(sorted(s))
        s = s_sorted
        t_sorted = "".join(sorted(t))
        t = t_sorted

        if(s == t):
            return True
        else:
            return False