class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        sizeNums = len(nums)
        ans = [0] * sizeNums
        for i in range(len(nums)):
            ans[i] = nums[i]
        final = ans + ans

        return final