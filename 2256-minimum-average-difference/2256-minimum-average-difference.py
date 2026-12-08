class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total=sum(nums)
        left=0
        mini = float('inf')
        ans = 0

        for i in range(n):
            left += nums[i]

            l_avg = left // (i + 1)

            if i == n - 1:
                r_avg = 0
            else:
                r_avg = (total - left) // (n - i - 1)

            diff = abs(l_avg - r_avg)

            if diff < mini:
                mini = diff
                ans = i

        return ans