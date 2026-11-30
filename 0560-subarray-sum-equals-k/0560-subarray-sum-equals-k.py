class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq={0:1}
        prefix=0
        ans=0
        for x in nums:
            prefix += x
            ans+= freq.get(prefix-k,0)
            freq[prefix]=freq.get(prefix,0)+1
        return ans
            
        