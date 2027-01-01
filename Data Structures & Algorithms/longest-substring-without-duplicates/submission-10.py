class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # maintain a dynamic sliding window
        # increment from right as long as new characters are being seen
        # when we run into a duplicate, shrink from left until string is unique again
        if s == "" or s == None:
            return 0
        left = 0
        seen = set()
        seen.add(s[left])
        right = 1
        max_length = 1
        length = len(s)
        while right < length:
            # if the character is new, add it to set
            curChar = s[right]
            if curChar not in seen:
                seen.add(curChar)
            # if it's not new, we need to keep shrinking until our window is distinct again
            else:
                while curChar in seen:
                    seen.remove(s[left])
                    left += 1
                seen.add(curChar)
            max_length = max(max_length, right - left + 1)
            right += 1
        return max_length

        
            

        