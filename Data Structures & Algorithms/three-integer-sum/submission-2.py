class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result=set()
        s=sorted(nums)
        for i in range(len(s)):
            left=i+1
            right=len(s)-1
            while left<right:
                total=s[i]+s[left]+s[right]
                if total<0:
                    left+=1
                elif total>0:
                    right-=1
                else:
                    result.add((s[i],s[left],s[right]))
                    left+=1
                    right-=1
        return [list(x) for x in result]


          
         