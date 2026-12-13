class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for num in nums:
            if not num in map: map[num]=0
            map[num]+=1
        min_heap = []
        for key,value in map.items():
            heapq.heappush(min_heap, (value, key))
            if len(min_heap)>k:
                heapq.heappop(min_heap)
        out = []
        while min_heap:
            out.append(heapq.heappop(min_heap)[1])
        return out

        
        