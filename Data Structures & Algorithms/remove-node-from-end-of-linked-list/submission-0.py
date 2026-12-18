# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        temp = head
        while temp:
            length += 1
            temp = temp.next
        
        removeIndex = length - n
        if removeIndex == 0:
            return head.next

        prev = None
        curr = head

        for _ in range(removeIndex):
            prev = curr
            curr = curr.next
        
        prev.next = curr.next
        curr.next = None

        return head
        


        