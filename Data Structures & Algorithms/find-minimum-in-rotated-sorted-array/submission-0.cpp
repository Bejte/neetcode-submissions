class Solution {
public:
    int findMin(vector<int> &nums) {
        int l = 0, r = nums.size() - 1;
        while (l < r)
        {
            int n = l + ((r - l)/2);
            if (nums[n] < nums[r])
            {
                r = n;
            }
            else 
            {
                l = n + 1;
            }
        }

        return nums[l];
    }
};
