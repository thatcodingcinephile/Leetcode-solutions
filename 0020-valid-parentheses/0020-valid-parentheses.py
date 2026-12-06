class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        p = {')': '(', '}': '{', ']': '['}

        for c in s:
            if c in p:
                if not st or st.pop() != p[c]:
                    return False
            else:
                st.append(c)

        return len(st) == 0