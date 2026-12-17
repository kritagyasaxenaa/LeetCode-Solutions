class Solution {
public:
    void sortColors(vector<int>& colors) {
            // required O(n)
            int left=0, right =colors.size()-1;
            while(left<colors.size()&&colors[left]==0){
                    left++;
                }
            while(right>-1&&colors[right]==2){
                    right--;
            }
            for(int i=left;i<=right&&left<=right;){
                if(colors[i]==0){
                    if(i<left){
                        i++;
                        continue;
                    }
                    colors[i]=colors[left];
                    colors[left]=0;
                    while(left<colors.size()&&colors[left]==0){
                        left++;
                    }
                }
                if(colors[i]==2){
                    colors[i]=colors[right];
                    colors[right]=2;
                    while(right>-1&&colors[right]==2){
                        right--;
                    }
                }
                if(colors[i]==1){
                    i++;
                }
            }
            
    }
};