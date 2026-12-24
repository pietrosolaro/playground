# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from platform import node
from site import check_enableusersite
from turtle import down, right


class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if root is None:
            return False
        is_binary_tree = True
        def disqualify_the_binary_tree(node, upstream_max_threshold = 2^31, upstream_min_threshold = -2^31):
            new_max_threshold = min(node.val, upstream_max_threshold)
            new_min_threshold = max(node.val, upstream_min_threshold)
            if node.left:
                if node.left >= new_max_threshold:
                    is_binary_tree = False
                else:
                    disqualify_the_binary_tree(node.left, new_max_threshold, new_min_threshold)
            if node.right:
                if node.right <= new_min_threshold:
                    is_binary_tree = False
                else:
                    disqualify_the_binary_tree(node.right, new_max_threshold, new_min_threshold)
        disqualify_the_binary_tree(root)
        return is_binary_tree
