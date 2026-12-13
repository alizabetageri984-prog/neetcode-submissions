
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""

        countT = {}
        window = {}

        for char in t:
            countT[char] = countT.get(char, 0) + 1

        have = 0
        need = len(countT)

        left = 0
        min_length = float("inf")
        result = [-1, -1]

        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            if char in countT and window[char] == countT[char]:
                have += 1

            while have == need:

                if (right - left + 1) < min_length:
                    min_length = right - left + 1
                    result = [left, right]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in countT and window[left_char] < countT[left_char]:
                    have -= 1

                left += 1

        if min_length == float("inf"):
            return ""

        return s[result[0]:result[1] + 1]
 
        