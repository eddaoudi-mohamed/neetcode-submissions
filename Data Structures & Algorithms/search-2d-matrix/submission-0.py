class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        l = 0 
        r = len(matrix) - 1
        m =0 
        n = len(matrix[0])
        while l <= r : 
            m = (l+r)//2
            if (target >= matrix[m][0] and  target <= matrix[m][n-1]) : 
                ll = 0
                rr = n - 1
                while ll <= rr : 
                    print(ll , rr)
                    mm = (ll+rr) // 2
                    if (target == matrix[m][mm] ) : 
                        return True
                    elif target > matrix[m][mm] : 
                        ll = mm + 1
                    else : 
                        rr = mm - 1
                return False
            elif target > matrix[m][n-1] : 
                l = m+1
            else : 
                r = m -  1
        return False

