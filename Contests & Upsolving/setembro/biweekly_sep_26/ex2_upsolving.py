# 4062. Transform Array Using Pair Operations
class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source)==sum(target)