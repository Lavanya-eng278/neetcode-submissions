class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        high={}
        for i in nums:
            if i not in high:
                high[i]=0
            high[i]+=1
        top=sorted(high,key=high.get,reverse=True)
        return top[:k]
        
