class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num = set(nums)
        best = 0
        for n in num:
            if n-1 in num:
                continue
            length = 1
            while True:
                if length + n in num:
                    length += 1
                    continue
                else:
                    break
            if length>best:
                best = length
        return best


        