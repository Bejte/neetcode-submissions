class Solution:
    def climbStairs(self, n: int) -> int:
        def repetitivePerm(n, a, b) -> int:
            def factorial(n) -> int:
                result = 1
                for i in range(1,1+n):
                    result = result*i
                return result
                
            return factorial(n) / (factorial(a) * factorial(b))
        
        ways = 0
        for i in range(int(n/2)+1):
            ways += repetitivePerm(n-i, n-(2*i), i )
        return int(ways)
        
         
        