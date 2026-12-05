class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]: 
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]
        for i, c in count.items():
            bucket[c].append(i)
        
        res = []
        for i in range(len(bucket)-1, 0, -1):
            for num in bucket[i]:
                res.append(num)
                k -= 1
                if k == 0:
                    return res
        return []