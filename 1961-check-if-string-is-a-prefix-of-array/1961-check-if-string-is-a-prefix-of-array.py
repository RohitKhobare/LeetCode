class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = []
        for word in words:
            curr.append(word)
            joined = "".join(curr)
            if joined == s:
                return True
            if len(joined) >= len(s):
                return False
        return False
