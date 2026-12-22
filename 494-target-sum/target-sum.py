class Solution:
    # def solve(self, nums, target, current_sum, current_idx):
    #     if current_idx >= len(nums):
    #         if current_sum == target:
    #             return 1
    #         return 0
    #     addition = self.solve(nums, target, current_sum + nums[current_idx], current_idx + 1)
    #     subtraction = self.solve(nums, target, current_sum - nums[current_idx], current_idx + 1)
    #     return addition + subtraction
    # def findTargetSumWays(self, nums: list[int], target: int) -> int:
    #     return self.solve(nums, target, 0, 0)

    def solve(self, nums, target, current_sum, current_idx, dp, total):
        if current_idx >= len(nums):
            if current_sum == target:
                return 1
            return 0
        if dp[current_idx][current_sum+total] != float('inf') :
            return dp[current_idx][current_sum+total]
        addition = self.solve(nums, target, current_sum + nums[current_idx], current_idx + 1, dp, total)
        subtraction = self.solve(nums, target, current_sum - nums[current_idx], current_idx + 1, dp, total)
        dp[current_idx][current_sum+total] = addition + subtraction
        return dp[current_idx][current_sum+total]
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        dp = [[float('inf')]*((total*2) + 1) for _ in range(len(nums))]
        return self.solve(nums, target, 0, 0, dp, total)