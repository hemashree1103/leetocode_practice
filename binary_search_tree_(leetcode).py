#98. Validate Binary Search Tree (leetcode)
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node,left,right):
            if not node:
                return True
            if not (node.val < right and node.val > left):
                return False
            return valid(node.left,left,node.val) and valid(node.right,node.val,right)
        return  valid(root,float(-inf),float(inf))
#230. Kth Smallest Element in a BST
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        n=0
        stack=[]
        cur=root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur=cur.left
            cur=stack.pop()
            n+=1
            if n==k:
                return cur.val
            cur=cur.right    
#235.lowest common ancester of a binary search tree
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        cur=root
        while cur:
            if p.val < cur.val and q.val < cur.val:
                cur=cur.left
            elif p.val >cur.val and q.val >cur.val:
                cur=cur.right
            else:
                return cur            
