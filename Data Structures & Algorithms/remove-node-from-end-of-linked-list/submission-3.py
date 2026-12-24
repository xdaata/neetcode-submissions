# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        k = 0
        while head:
            head = head.next
            k += 1
        
        head = dummy

        for _ in range(k - n):
            head = head.next
        
        head.next = head.next.next

        return dummy.next