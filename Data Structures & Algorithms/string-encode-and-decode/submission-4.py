class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
             encoded += f"{len(s)}#{s}"
        return encoded

    def decode(self, s: str) -> List[str]:
        print(s)
        decoded = []
        i = 0

        while i < len(s):
            length = s[i]
            while s[i + 1] != "#":
                length += s[i + 1]
                i += 1
            deli = i + 1
            next_encode = deli + int(length) + 1
            dec = s[deli + 1 : next_encode]
            decoded.append(dec)
            i = next_encode

        return decoded



