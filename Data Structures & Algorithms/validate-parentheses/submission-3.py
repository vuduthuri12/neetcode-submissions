class Solution:
    def isValid(self, s: str) -> bool:
        dic = {')':'(','}':'{',']':'['}

        st = []
        for i in s:
            if i in dic:
                if(len(st)!=0 and st[-1] == dic[i]):
                    st.pop()
                else:
                    return False
            else:
                st.append(i)

        if len(st) == 0:
            return True
        else:
            return False


            
            