class Solution {
public:
    int rob(vector<int>& nums) {
        if(nums.size() == 1)
        {
            return nums[0];
        }
        
        vector<int> gains;
        gains.push_back(nums[0]);
        gains.push_back(max(gains[0], nums[1]));

        for (int i = 2; i < nums.size(); i++)
        {
            gains.push_back(max(gains[i-1], gains[i-2]+nums[i]));
        }

        return gains[nums.size()-1];
    }
};
