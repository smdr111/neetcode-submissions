class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        def merge_list(list1, list2):
            dummy = temp = ListNode()
            while list1 and list2:
                if list1.val <= list2.val:
                    temp.next = list1
                    list1 = list1.next
                else:
                    temp.next = list2
                    list2 = list2.next
                temp = temp.next
            temp.next = list1 or list2
            return dummy.next

        def helper(lo, hi):
            if lo >= hi:
                return None
            if hi - lo == 1:
                return lists[lo]
            mid = (lo + hi) // 2
            return merge_list(helper(lo, mid), helper(mid, hi))

        return helper(0, len(lists))