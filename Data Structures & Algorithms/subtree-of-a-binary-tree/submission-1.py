
from collections import deque

class Solution:
    def isSubtree(self, root, subRoot):

        if not subRoot:
            return True
        if not root:
            return False

        q1 = deque([root])

        while q1:
            current = q1.popleft()

            if current.val == subRoot.val:
                q2 = deque([current])
                q3 = deque([subRoot])

                same = True

                while q2 and q3:
                    node1 = q2.popleft()
                    node2 = q3.popleft()

                    if node1 is None and node2 is None:
                        continue

                    if (node1 is None or node2 is None
                            or node1.val != node2.val):
                        same = False
                        break

                    q2.append(node1.left)
                    q2.append(node1.right)
                    q3.append(node2.left)
                    q3.append(node2.right)

                if same and not q2 and not q3:
                    return True

            if current.left:
                q1.append(current.left)

            if current.right:
                q1.append(current.right)

        return False
