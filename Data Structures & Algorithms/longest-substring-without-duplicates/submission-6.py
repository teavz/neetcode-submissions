class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        l = 0
        r = 0
        seen = set()
        while r < len(s):
            while l < r:
                seen.add(s[l])
                while r < len(s) and s[r] not in seen:
                    seen.add(s[r])
                    best = max(best, r - l + 1)
                    r+=1
                seen.remove(s[l])
                l+=1
            r+=1
            best = max(1, best)
        return best