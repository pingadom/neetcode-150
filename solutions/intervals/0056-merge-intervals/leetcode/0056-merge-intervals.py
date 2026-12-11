class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []
        s,m = intervals[0]
        ptr,maxi = 0, m
        for item in intervals:
            if item[0] <= maxi:
                m = max(m,item[1])
            else:
                res.append([s,m])
                s,m = item
            maxi = max(maxi,item[1])
        res.append([s,m])
        
        return res
            
            

        