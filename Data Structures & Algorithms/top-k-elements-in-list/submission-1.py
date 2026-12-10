class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen={}
        for num in nums:
            seen[num]=seen.get(num,0)+1
        heap=[]
        for num,count in seen.items():
            heapq.heappush(heap,(count,num))
            if len(heap)>k:
                heapq.heappop(heap)
        result=[]
        for count,num in heap:
            result.append(num)
        return result

        