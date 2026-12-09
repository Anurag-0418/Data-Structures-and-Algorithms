# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head == None: 
            return None
        prev = None
        temp = head
        while temp:
            if temp.val == val:
                if temp == head:
                    temp = temp.next
                    head = temp
                elif temp.next == None:
                    prev.next = None
                    return head
                else:
                    prev.next = temp.next
                    temp.next = None
                    temp = prev.next
            else:
                prev = temp
                temp = temp.next
        return head
            


        