# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque

        if not root:

            return []

        queue = deque([root])

        output = [[root.val]]

        while queue:

            cur = []
            
            for _ in range(len(queue)):

                node = queue.popleft()

                if node.left:

                    cur.append(node.left.val)
                    queue.append(node.left)

                if node.right:

                    cur.append(node.right.val)
                    queue.append(node.right)

            if cur:
                output.append(cur)

        return output




        