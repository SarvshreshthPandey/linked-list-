# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        dummy = ListNode(0)
        dummy.next = head

        before = dummy

        # Left position se pehle wale node tak pahucho
        for i in range(0, left - 1):
            before = before.next

        # Reversing section ka first node save karo
        tail = before.next

        current = tail
        previous = None

        # Sirf left se right tak reverse karenge
        for i in range(0, right - left + 1):

            node_next = current.next

            current.next = previous

            previous = current

            current = node_next

        # Reversed section ko original list se connect karo
        before.next = previous

        tail.next = current

        return dummy.next