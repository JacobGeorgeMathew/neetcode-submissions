class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string += format(len(i)) + "#" + i
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        length = len(s)
        while i < length:
            a = s.find("#",i)
            strlen = int(s[i:a])
            decoded_strs.append(s[a+1:a+strlen+1])
            i = a + strlen + 1

        return decoded_strs