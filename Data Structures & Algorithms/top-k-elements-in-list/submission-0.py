class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result_list = []

        hash_map = defaultdict(int)

        for i in nums:
            hash_map[i] += 1

        sorted_by_values = dict(sorted(hash_map.items(), key=lambda item: item[1], reverse=True))

        return list(sorted_by_values)[0:k]