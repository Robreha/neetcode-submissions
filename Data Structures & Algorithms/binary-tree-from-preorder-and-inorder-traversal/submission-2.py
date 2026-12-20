# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index = {val: i for i, val in enumerate(inorder)}
        pre = 0  # next root in preorder

        def build(left, right):
            nonlocal pre
            if left > right:          # empty range = no subtree
                return None

            root = TreeNode(preorder[pre])
            pre += 1
            mid = index[root.val]

            root.left = build(left, mid - 1)    # must build left first
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)