# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None

        cur = head
        k = 0

        while cur:
            cur = cur.next
            k += 1

        if k == n:
            return head.next

        cur = head
        n = k - n
        i = 0

        while cur:
            if i == n - 1:
                cur.next = cur.next.next
                break

            cur = cur.next
            i += 1

        return head

        