class Solution:

    def encode(self, strs: List[str]) -> str:
        final_str = ""

        for i in strs:
            final_str = final_str + "~" + str(len(i)) + "~" + i

        return final_str

    def decode(self, s: str) -> List[str]:
        word = ""
        result = []
        prev = False
        count = 0

        i = 0

        while (i in range(len(s))):
            x = i + 1
            s_count = ""
            while (s[x] != "~"):
                s_count = s_count + s[x]
                x += 1
            
            i = x + 1

            word_count = int(s_count)
            for z in range(i, i + word_count):
                word = word + s[z]

            result.append(word)
            word = ""
            i = i + word_count

        return result