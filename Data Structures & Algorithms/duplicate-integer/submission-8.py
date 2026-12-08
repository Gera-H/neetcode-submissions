class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setN = set()
        for i in nums:
            setN.add(i)
        if len(setN) == len(nums):
            return False
        else:
            return True