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
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        stack<TreeNode*> s1;
        stack<TreeNode*> s2;
        if (root1) s1.push(root1);
        if (root2) s2.push(root2);

        while (!s1.empty() || !s2.empty()) {
            auto l1 = next_leaf(s1);
            auto l2 = next_leaf(s2);

            if (l1 == nullptr && l2 == nullptr) {
                continue;
            }
            if (l1 == nullptr || l2 == nullptr) {
                return false;
            }

            if (l1->val != l2->val) {
                return false;
            }
        }

        return true;
    }

    TreeNode* next_leaf(stack<TreeNode*>& s) {
        while (!s.empty()) {
            auto node = s.top();
            s.pop();

            if (node->left == nullptr && node->right == nullptr) {
                return node;
            }
            if (node->right != nullptr) {
                s.push(node->right);
            }
            if (node->left != nullptr) {
                s.push(node->left);
            }
            
        }

        return nullptr;

    }



};