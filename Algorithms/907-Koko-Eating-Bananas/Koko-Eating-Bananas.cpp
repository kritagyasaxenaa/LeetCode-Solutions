class Solution {
public:
    int eat(vector<int>& piles,int h, int curr ){
       int sum=0;
        for (int a: piles){
         sum+=(a-1)/curr+1;
         if(sum>h){
            return false;
         }
        }
        if(sum<=h)
            return true;
        return false;
    }
    int minEatingSpeed(vector<int>& piles, int h) {
        int high=*max_element(piles.begin(),piles.end());
        int low=1;
        int ret=high;
        while(high>=low){
            int mid= low+(high-low)/2;
            if(eat(piles,h,mid)){
                ret=mid;
                high=mid-1;
            }
            else{
                low=mid+1;
            }
        }
        return ret;
    }
};