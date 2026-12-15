class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        '''
        for i in range(len(nums)):
            j = i+1
            for j in range(len(nums)):
                if(nums[i]+nums[j]==target and i != j):
                    return [i, j]

        '''
        #{0: 3, 1: 4, 2: 5, 3: 6}

        seen = {}
        for index, value in enumerate(nums):
            need = target - value
            if need in seen:
                return [seen[need], index]
            seen[value] = index


