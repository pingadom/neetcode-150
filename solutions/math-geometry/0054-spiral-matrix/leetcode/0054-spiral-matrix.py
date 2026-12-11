class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        seen = {}
        res = []
        w = len(matrix[0])
        h = len(matrix)
        ptr = (0,0)
        d = [(0,1),(1,0),(0,-1),(-1,0)]
        d_p = 0

        while len(seen) < w * h:
            seen[ptr] = None
            res.append(matrix[ptr[0]][ptr[1]])
            t_ptr = (ptr[0]+d[d_p][0],ptr[1]+d[d_p][1])
            if 0 <= t_ptr[0] < h and 0 <= t_ptr[1] < w and t_ptr not in seen:
                ptr = t_ptr
            else:
                d_p = (d_p + 1)%4
                ptr = (ptr[0]+d[d_p][0],ptr[1]+d[d_p][1])
        
        return res
            

