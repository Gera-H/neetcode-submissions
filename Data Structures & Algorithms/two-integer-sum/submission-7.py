class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = {}
        for i in range(len(nums)):
            res = target - nums[i]
            if res in temp:
                return [temp[res],i]
            temp[nums[i]] = i