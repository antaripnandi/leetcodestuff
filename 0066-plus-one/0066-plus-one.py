class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
       digits = int("".join(map(str, digits)))+1
       digits = [int(d) for d in str(digits)]
       return digits