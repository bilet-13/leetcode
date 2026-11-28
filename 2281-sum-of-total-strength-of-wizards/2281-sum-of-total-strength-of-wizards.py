class Solution:
    def totalStrength(self, strength: list[int]) -> int:
        stack = []
        n = len(strength)
        left = [-1 for _ in range(len(strength))]
        right = [n for _ in range(n)]
        MOD = 10**9 + 7

        for i in range(n):
            while stack and strength[stack[-1]] >= strength[i]:
                right[stack.pop()] = i
            left[i] = stack[-1] if stack else -1
            stack.append(i)

        p = [0 for _ in range(n + 1)]
        for i in range(n):
            p[i + 1] = p[i] + strength[i]
        
        pp = [0 for _ in range(n + 2)]
        for i in range(n + 1):
            pp[i + 1] = pp[i] + p[i]

        ans = 0
        for i in range(n):
            l = left[i]
            r = right[i]

            left_part = (i - l) * (pp[r + 1] - pp[i + 1])
            right_part = (r - i) * (pp[i + 1] - pp[l + 1])

            ans = (ans + strength[i] * (left_part - right_part)) % MOD

        return ans % MOD