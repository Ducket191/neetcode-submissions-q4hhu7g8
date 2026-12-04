class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        mi, ma = min(nums), max(nums)
        r = ma - mi + 1
        if len(set(nums)) != len(nums):
            return False
        if len(set(nums)) != r:
            return False
        container = [mi + i for i in range(r)]
        c = set(container)
        for item in nums:
            if item not in c:
                return False
        return True