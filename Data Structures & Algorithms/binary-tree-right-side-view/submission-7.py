# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        from collections import deque
        if not root:
            return []

        queue = deque([root])

        output = [root.val]

        while queue:
            cur = None
            for _ in range(len(queue)):

                node = queue.popleft()

                if node.left:

                    queue.append(node.left)
                    cur = node.left.val

                if node.right:

                    queue.append(node.right)
                    cur= node.right.val
            
            if cur:

                output.append(cur)

        return output

                

