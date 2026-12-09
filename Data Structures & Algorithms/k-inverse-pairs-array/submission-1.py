class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        old = [1] + [0] * k

        for i in range(2, n + 1):
            new = [0] * (k + 1)
            new[0] = 1                          # NEW: 0 pairs is always 1 way

            for j in range(1, k + 1):           # CHANGED: start from 1
                new[j] = new[j - 1] + old[j]    # NEW: a number enters the window
                if j >= i:
                    new[j] -= old[j - i]        # NEW: a number leaves the window
                new[j] %= MOD

            old = new

        return old[k]