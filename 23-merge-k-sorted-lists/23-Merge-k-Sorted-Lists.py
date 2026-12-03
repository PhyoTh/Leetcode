# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if len(lists) == 0:
            return None
        
        while len(lists) > 1:
            n_lists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i + 1 < len(lists) else None
                n_lists.append(self.mergeTwoLists(l1, l2))
            lists = n_lists
        
        return lists[0]
    
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        if list2 is None:
            return list1
        
        head = ListNode(-1)
        walker = head
        
        while list1 and list2:
            if list1.val <= list2.val:
                walker.next = list1
                list1 = list1.next
            else:
                walker.next = list2
                list2 = list2.next
            walker = walker.next
        
        walker.next = list1 if list1 else list2
        return head.next