class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int>op={-1,-1};
        for(auto it=nums.begin();it!=nums.end();it++){
            auto var=find(it+1,nums.end(),target-*it);
            if(var!=nums.end()){
                op[0]=it-nums.begin();
                op[1]=var-nums.begin();
                return op;
            }
        }
        return op;

    }
};