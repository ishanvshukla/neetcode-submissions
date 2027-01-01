class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # slide a window of size len(s1) over s2 to see if there is a permutation

        left = 0
        right = len(s1) - 1

        while right < len(s2):
            s2_substring = s2[left:right + 1]
            print("checking",s2_substring)
            if sorted(s1) == sorted(s2_substring):
                return True
            left += 1
            right += 1
        return False
        