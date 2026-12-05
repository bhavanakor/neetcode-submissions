class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for ch in s:
            if ch=="(" or ch=="[" or ch=="{":
                stack.append(ch)
            elif stack!=[]:
                a=stack.pop()
                if ch==")" and a!="(":
                    return False
                elif ch=="}" and a!="{":
                    return False
                elif ch=="]" and a!="[":
                    return False
            else:
                return False
        return len(stack)==0

        