class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs:
            encoded_str += f"{len(s)}#{s}"

        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            decoded_strs.append(s[j+1:length+1+j])
            i = length + j + 1

        return decoded_strs