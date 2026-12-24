class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group={}
        for st in strs:
            s=''.join(sorted(st))
            if s not in group:
                group[s]=[]
            group[s].append(st)
        return list(group.values())



            
 