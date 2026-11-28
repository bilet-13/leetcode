class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        left = [-1 for _ in range(n)]
        right = [n for _ in range(n)]
        stack = []
        MOD = 10**9 + 7

        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                right[stack.pop()] = i
            left[i] = stack[-1] if stack else -1
            stack.append(i)

        ans = 0
        for i in range(n):
            ans = (ans + (arr[i] * (i - left[i]) * (right[i] - i))) % MOD

        return ans % MOD

        
        