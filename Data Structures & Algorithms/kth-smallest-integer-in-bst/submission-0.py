# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        output = [root.val]

        def dfs(node):

            if not node:

                return

            if node.left:

                output.append(node.left.val)
                dfs(node.left)

            if node.right:

                output.append(node.right.val)
                dfs(node.right)

        dfs(root)

        output.sort()

        k -= 1
        i = 0
        print(output)
        while i < len(output):

            if i == k:

                return output[i]

            i += 1

        


        