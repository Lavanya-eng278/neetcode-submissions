class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        high={}
        for num in nums:
            if num not in high:
                high[num]=0
            high[num]+=1
        top=sorted(high,key=high.get,reverse=True)
        return top[:k]
        

        
