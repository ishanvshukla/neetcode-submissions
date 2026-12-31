class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # maintain a sliding window
        # increment from right when a new character is seen
        # decrement from left until each character's value is 1
        # need a hashmap because we need to track the counts of each character
        if s == "" or s == None:
            return 0
        if len(s) < 2:
            return 1
        seen = {}
        left = 0
        seen[s[left]] = 1
        maxLen = 1
        for right in range(1, len(s)):
            curChar = s[right]
            if curChar in seen:
                seen[curChar] += 1
                while seen[curChar] > 1:
                    seen[s[left]] -= 1
                    left += 1
            else:
                seen[curChar] = 1
            maxLen = max(maxLen, right - left + 1)
        return maxLen
            
            

        