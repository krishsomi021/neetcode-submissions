from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #key = the actual value in array
        #value = its frequency in the array

        seen = set()

        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        return False

        
