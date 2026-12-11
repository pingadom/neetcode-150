from bisect import insort

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]: 
        insort(intervals,newInterval)
        res = []

        for start, end in intervals:
            if res and start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])



        return res
        