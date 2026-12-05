class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        newlist={}
        listt=[]
        for word in strs:
            new="".join(sorted(word))
            if new not in newlist:
                newlist[new]=[word]
            else:
                newlist[new].append(word)
        result=list(newlist.values())
        return result



        