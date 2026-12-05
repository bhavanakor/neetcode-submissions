class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for index,val in enumerate(nums):
            num=target-val
            if num not in seen:
                seen[val]=index
            else:
                return [seen[num],index]

        