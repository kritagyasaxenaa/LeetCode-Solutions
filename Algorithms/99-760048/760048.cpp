/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    void preOrder(TreeNode* root, vector<pair<int,TreeNode*>>& ret){
        if(!root){
            return;
        }
        preOrder(root->left,ret);
        ret.push_back({root->val,root});
        preOrder(root->right,ret);
        return;
    }
    void recoverTree(TreeNode* root) {
        if(!root){
            return;
        }
        vector<pair<int,TreeNode*>>a,b;
        preOrder(root,a);
        b=a;
        sort(b.begin(),b.end());
        for(int i=0;i<b.size();i++){
            a[i].second->val=b[i].first;
        }
        return;
    }
};