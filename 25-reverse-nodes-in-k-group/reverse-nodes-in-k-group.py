# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self, head : ListNode | None, lastconnector : ListNode | None) -> ListNode | None:
        temp = head
        prev = None
        while temp != None:
            new = temp.next
            temp.next = prev
            prev = temp
            temp = new
        if lastconnector:
            lastconnector.next = prev
        return prev, head
            
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        temp = head
        counter = 1
        swap = 0
        final_head = head
        connector = None
        while temp:
            if counter != k:
                temp = temp.next
                counter += 1
            else:
                nextnode = temp.next
                temp.next = None
                newhead, connector = self.reverse(head, connector)
                connector.next = nextnode
                temp = nextnode
                head = temp
                swap += 1
                counter = 1
                if swap == 1:
                    finalhead = newhead
        return finalhead


            


        