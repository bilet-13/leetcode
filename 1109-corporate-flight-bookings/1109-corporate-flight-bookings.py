class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        diffflight = [0 for _ in range(n)]

        for f, l, s in bookings:
            diffflight[f - 1] += s
            if l < n:
                diffflight[l] -= s

        result = [0 for _ in range(n)]
        result[0] = diffflight[0]
        for i in range(1, n):
            result[i] = result[i - 1] + diffflight[i]

        return result
        