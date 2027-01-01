class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        max_length = 0
        for right in range(len(s)):
            # while our current character is already seen, shrink the window from the left
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            # add the current character and check the length
            seen.add(s[right])
            max_length = max(max_length, right - left + 1)
        return max_length