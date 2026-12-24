class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store={}
        for s in strs:
            st=''.join(sorted(s))
            if st not in store:
                store[st]=[]
            store[st].append(s)
        return list(store.values())
