# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        stack = []
        slow, fast = head, head
        while fast and fast.next:
            stack.append(slow.val)
            slow = slow.next
            fast = fast.next.next
        
        if fast != None: # odd
            slow = slow.next
        
        while slow and stack:
            if stack.pop() != slow.val:
                return False
            slow = slow.next
        return True