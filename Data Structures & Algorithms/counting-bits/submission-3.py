class Solution:
    def convert_to_binary(self, value: int) -> List[int]:
        result = []
        while value:
            value, remainder = divmod(value, 2)
            result.append(remainder)
        return result[::-1]

    def countBits(self, n: int) -> List[int]:
        return [sum(self.convert_to_binary(i)) for i in range(n + 1)]