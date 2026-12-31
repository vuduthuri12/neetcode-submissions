# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        ctn = 0
        temp = head
        while temp:
            ctn+=1
            temp = temp.next
        if ctn == n:
            return head.next
        rem = ctn-n
        curr = head
        for i in range(rem-1):
            curr = curr.next
        curr.next = curr.next.next

        return head

        

