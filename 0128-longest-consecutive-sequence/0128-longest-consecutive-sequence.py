class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        st = set(nums)
        maxi = 0

        for x in st:
            if x - 1 not in st:
                ans = 1

                while x + 1 in st:
                    ans += 1
                    x += 1

                maxi = max(maxi, ans)

        return maxi