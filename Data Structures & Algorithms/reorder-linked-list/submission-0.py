# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast = head,head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev,curr = None,slow.next
        slow.next = None
        while curr:
            after = curr.next
            curr.next = prev
            prev = curr
            curr = after
        
        temp = head
        while temp and prev:
           temp1,prev1 = temp.next,prev.next
           temp.next,prev.next = prev,temp1
           temp,prev = temp1,prev1
        




        


        