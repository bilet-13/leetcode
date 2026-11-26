class Solution:
    def findScore(self, nums: List[int]) -> int:
        marked = set()
        score = 0

        min_heap = []
        for i in range(len(nums)):
            heapq.heappush(min_heap, (nums[i], i))

        while min_heap:
            num, idx = heapq.heappop(min_heap)
            if idx in marked:
                continue
            
            score += num
            marked.add(idx)
            marked.add(idx - 1)
            marked.add(idx + 1)
        
        return score

        
        