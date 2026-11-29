# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        p1, p2 = l1, l2
        p3 = ListNode()
        res = p3
        carry = 0

        while p1 or p2:
            if p1 and p2:
                temp = p1.val + p2.val + carry
            elif p1:
                temp = p1.val + carry
            else:
                temp = p2.val + carry
            if carry > 0:
                carry -= 1

            if temp >= 10:
                temp -= 10
                carry += 1
            p3.next = ListNode()
            p3.next.val = temp

            if p1:
                p1 = p1.next
            if p2:
                p2 = p2.next
            p3 = p3.next
        if carry > 0:
            p3.next = ListNode(carry)
        return res.next
        