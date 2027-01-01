class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        zeros = nums.count(0)
        for _ in range(zeros):
            nums.remove(0)
            nums.append(0)
