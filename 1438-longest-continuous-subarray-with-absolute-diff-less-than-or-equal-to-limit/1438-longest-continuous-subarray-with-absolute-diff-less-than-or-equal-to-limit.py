class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        maxs = deque()
        mins = deque()
        result = -float("inf")
        start = 0

        for i, v in enumerate(nums):
            while maxs and nums[maxs[-1]] <= v:
                maxs.pop()
            maxs.append(i)

            while mins and nums[mins[-1]] >= v:
                mins.pop()
            mins.append(i)

            while mins and maxs and (nums[maxs[0]] - nums[mins[0]]) > limit:
                start = min(maxs[0], mins[0]) + 1
                while maxs and maxs[0] < start:
                    maxs.popleft()
                while mins and mins[0] < start:
                    mins.popleft()
            result = max(result, i - start + 1)

        return result



        