class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        group={}
        for num in nums:
            if num not in group:
                group[num]=0
            group[num]+=1
        top=sorted(group,key=group.get,reverse=True)
        return top[:k]