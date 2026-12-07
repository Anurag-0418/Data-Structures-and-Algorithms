# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head == None or head.next == None:
            return head
        last = None
        front = head
        while front.next != None:
            temp = front.next
            front.next = last
            last = front
            front = temp
        front.next = last
        return front
        