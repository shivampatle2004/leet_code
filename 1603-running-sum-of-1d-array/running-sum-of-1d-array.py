class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        l1 = []
        l1.append(nums[0])

        for i in range(1, len(nums)):
            l1.append(l1[-1] + nums[i])

        return l1