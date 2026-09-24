class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int length = size(nums);
        int sum = 0;
        vector<int> index;
        

        for (int i = 0; i < length; i++){
            for (int j = i + 1; j < length; j++){
                sum = nums[i] + nums[j];

                if (sum == target){
                    index.push_back(i);
                    index.push_back(j);
                    return index;
                }
            }
        }
    }
};
