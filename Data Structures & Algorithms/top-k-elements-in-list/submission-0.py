class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        for n in nums:
            if n in seen:
                seen[n]+=1
            else:
                seen[n] = 1

        sorted_num = sorted(
            seen.keys(),
            key=lambda x: seen[x],
            reverse = True 
        )

        return sorted_num[:k]