class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int> output(2 * nums.size());
        for (int i = 0; i < nums.size(); i++) {
            output[i] = nums[i];
            output[i + nums.size()] = nums[i];
        }
        return output;
    }
};