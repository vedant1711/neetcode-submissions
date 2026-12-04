class Solution:
    def isValid(self, s: str) -> bool:
        st = []

        for ch in s:
            if ch == "(" or ch == "{" or ch == "[":
                st.append(ch)
            elif ch == ")":
                if not st:
                    return False
                if st.pop() != "(":
                    return False
            elif ch == "}":
                if not st:
                    return False
                if st.pop() != "{":
                    return False
            elif ch == "]":
                if not st:
                    return False
                if st.pop() != "[":
                    return False

        if st == []:
            return True
        else:
            return False

                