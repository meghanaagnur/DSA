class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = {}
        for char in s:
            counts[char] = counts.get(char,0) + 1
        for i,key in enumerate(s):
            if counts[key]==1:
                return i
        return -1
