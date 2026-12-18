class Solution {
public:
    int climbStairs(int n) {
        int ways = 0;
        for(int i = 0; i <= n/2; i++){
            ways += repetitivePerm(n-(2*i), i);
        }
        return ways;
    }
    int repetitivePerm(int a, int b){
        return(factorial(a+b)/(factorial(a)*factorial(b)));
    }
    long double factorial(int n){
        long double result = 1;
        for(int i = 2; i <= n; i++){
            result = result * i;
        }
        return result;
    }
};
