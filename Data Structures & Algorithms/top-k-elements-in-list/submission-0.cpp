#include <algorithm>
#include <vector>
using namespace std;

class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        vector<int> different_nums;
        vector<int> counts;

        for (int i = 0; i < nums.size(); i++) {
            int num = nums[i];  // was undeclared

            // Check if we've seen this number before
            if (std::find(different_nums.begin(), different_nums.end(), num) == different_nums.end()) {
                
                // Count how many times num appears
                int count = 0;  // must reset per number, not per outer loop
                for (int j = 0; j < nums.size(); j++) {  // must search whole array, not just j = i+1
                    if (nums[j] == num) {
                        count += 1;
                    }
                }

                different_nums.push_back(num);   // push_back not pushback
                counts.push_back(count);
            }
        }

        // Sort different_nums by their counts, descending
        // Build index array and sort by count
        vector<int> indices(different_nums.size());
        for (int i = 0; i < indices.size(); i++) indices[i] = i;

        sort(indices.begin(), indices.end(), [&](int a, int b) {
            return counts[a] > counts[b];  // descending by frequency
        });

        // Take top k
        vector<int> result;
        for (int i = 0; i < k; i++) {
            result.push_back(different_nums[indices[i]]);
        }
        return result;
    }
};