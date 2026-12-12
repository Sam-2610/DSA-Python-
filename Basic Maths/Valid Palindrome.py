class Solution:
    def is_alpha_numeric(self, ch):
        return ('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9')

    def to_lower_char(self, ch):
        if 'A' <= ch <= 'Z':
            return chr(ord(ch) + 32)
        return ch

    def isPalindrome(self, s):
        left, right = 0, len(s) - 1

        while left < right:
            # Skip non-alphanumeric characters
            while left < right and not self.is_alpha_numeric(s[left]):
                left += 1
            while left < right and not self.is_alpha_numeric(s[right]):
                right -= 1

            if self.to_lower_char(s[left]) != self.to_lower_char(s[right]):
                return False

            left += 1
            right -= 1

        return True