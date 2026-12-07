class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Clean up the array (O(n)) only keep alphanumeric chars
        # Then two pointers, left and right, compare each char.
        cleaned = []
        for a in s:
            if a.isalnum():
                cleaned.append(a.lower())
        print(cleaned)
        left, right = 0, len(cleaned) - 1
        while left < right:
            left_elem = cleaned[left]
            right_elem = cleaned[right]
            if left_elem != right_elem:
                return False
            left += 1
            right -= 1
        return True

            

        