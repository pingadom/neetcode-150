class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        ptr = len(digits)-1
        digits[ptr] += 1

        while digits[ptr] > 9:
            digits[ptr] = 0
            if ptr - 1 >= 0:
                digits[ptr-1] += 1
            else:
                digits.insert(0,1)
            ptr -= 1
        
        return digits
        