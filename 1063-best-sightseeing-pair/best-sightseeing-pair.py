class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        # i think we use 
        best_left = 0
        max_score = 0
        for right in range(len(values)):
            max_score = max(max_score, values[right] + best_left - right)
            best_left = max(best_left, values[right] + right)
        
        return max_score