class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # sliding window:
        # grow the window until we have the substring
        # then shrink it while our string is still valid
        # this may not be the shortest substring, so we still need to check all the way until the end
        if len(t) > len(s):
            return ""

        # make a HM of t
        t_counts = {}
        for c in t:
            t_counts[c] = t_counts.get(c, 0) + 1

        left = 0
        right = 0
        left_idx = 0
        right_idx = 0
        min_length = float('inf')
        substring_counts = {}
        while right < len(s):
            # grow the window while we are looking for the matching letters
            while not all(substring_counts.get(c, 0) >= t_counts[c] for c in t_counts) and right < len(s):
                substring_counts[s[right]] = substring_counts.get(s[right], 0) + 1
                right += 1
            # we hit the end without finding the substring
            if not all(substring_counts.get(c, 0) >= t_counts[c] for c in t_counts):
                continue
            # now it contains the substring but may contain excess letters, so shrink from left
            # the current letter either doesn't exist in t or we have too many of them
            while s[left] not in t_counts or substring_counts[s[left]] > t_counts[s[left]]:
                substring_counts[s[left]] -= 1
                left += 1
            # now left and right are storing the correct indexes, so store those if it's the shortest
            if right - left < min_length:
                left_idx = left
                right_idx = right
                min_length = right - left
            # move left over by 1 and start searching for a smaller one
            substring_counts[s[left]] -= 1
            left += 1
        return s[left_idx:right_idx]