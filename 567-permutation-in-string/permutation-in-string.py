class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter
        wind = len(s1)
        permu = Counter(s1)
        left = 0
        right = wind - 1
        while left<len(s2):
            window = s2[left:right+1]
            count_window = Counter(window)
            if count_window == permu:
                return True
            left += 1
            right += 1
        return False