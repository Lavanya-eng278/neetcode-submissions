class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevHashmap={}
        for i, n in enumerate(nums):
            diff=target-n
            if diff in prevHashmap:
                return [prevHashmap[diff],i]
            prevHashmap[n]=i


        