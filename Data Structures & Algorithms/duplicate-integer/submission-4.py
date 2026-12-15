from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #key = the actual value in array
        #value = its frequency in the array

        frequency = defaultdict(int)

        for num in nums:
            frequency[num] += 1
        
        
        for count in frequency.values():
            if(count > 1):
                return True
        return False
