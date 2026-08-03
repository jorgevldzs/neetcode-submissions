class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for element in strs:
            encoded_string += (element + "±±±")

        return encoded_string

    def decode(self, s: str) -> List[str]:
        strs = s.split("±±±")
        decoded_strs = []

        for element in strs[:len(strs) - 1]:
            decoded_strs.append(element)

        return decoded_strs
