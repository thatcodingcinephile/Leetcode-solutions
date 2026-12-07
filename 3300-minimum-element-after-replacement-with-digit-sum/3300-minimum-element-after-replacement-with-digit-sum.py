class Solution:
    def minElement(self, nums: List[int]) -> int:
        def sumo(x):
            if x<=9:
                return x
            else:
                return x%10+sumo(x//10)
        return min(list(map(sumo,nums)))