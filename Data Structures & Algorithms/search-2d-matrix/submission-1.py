class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix)-1, len(matrix[0])-1
        l1, r1 = 0, m
        l2, r2 = 0, n
        flag = 1
        

        while(l1<=r1):
            v_mid = (l1 + r1)//2
            if target >= matrix[v_mid][0] and target <= matrix[v_mid][n]:
                break
            elif target > matrix[v_mid][0]:
                l1 = v_mid + 1
            else:
                r1 = v_mid - 1

        while(l2<=r2):
            m = (l2 + r2)//2
            if matrix[v_mid][m]==target:
                return True
            elif matrix[v_mid][m] > target:
                r2 = m-1
            else:
                l2 = m+1

        return False

            

        