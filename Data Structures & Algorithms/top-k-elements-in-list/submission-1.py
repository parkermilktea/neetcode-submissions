class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        for i in nums :
            count = 1
            if i not in result :
                result[i] = count
            else :
                result[i] += 1
        result = sorted(result.items(), key = lambda x:-x[1])
        return list(dict(result))[:k]
        