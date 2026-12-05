class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen={}
        for x in nums:
            if x in seen:
                seen[x]+=1
            else:
                seen[x]=1
        for count in seen.values():
            if count>=2:
                return True
        else:
            return False

                

        