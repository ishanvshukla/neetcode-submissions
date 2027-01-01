class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # replace characters with the most frequent character in the substring
        # this is because it is the least # of changes that makes it uniform
        seen = {}
        left = 0
        seen[s[left]] = 1
        right = 1
        maxLen = 1
        # anything not the most freq character needs to be replaced
        while right < len(s):
            curChar = s[right]
            # if current character in HM just increment
            if curChar in seen:
                seen[curChar] += 1
            else:
                seen[curChar] = 1
            # what to do when otherChars = k
            # shrink window from left until condition is satisfied
            while (right - left + 1) - (max(seen.values())) > k:
                seen[s[left]] -= 1
                left += 1
            maxLen = max(maxLen, right - left + 1)
            right += 1
        return maxLen


            
        