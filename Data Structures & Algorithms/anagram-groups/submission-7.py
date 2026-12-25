class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group={}
        for word in strs:
            new_word=''.join(sorted(word))
            if new_word not in group:
                group[new_word]=[]
            group[new_word].append(word)
        return list(group.values())

