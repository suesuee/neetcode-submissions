class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for _ in range(len(nums) + 1)]

        for n in nums: 
            count[n] = 1 + count.get(n, 0) 
        for n, freq in count.items(): 
            frequency[freq].append(n) 

        res = []
        for i in range(len(frequency) - 1, 0, -1):
            for num in frequency[i]: 
                res.append(num)
                if len(res) == k: 
                    return res