# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(0)
        new=dummy
        cur1=list1
        cur2=list2
        while cur1 and cur2:
            if cur1.val<=cur2.val:
                new.next=cur1
                next=cur1.next
                cur1=next
            else:
                new.next=cur2
                next=cur2.next
                cur2=next
            new=new.next
            
        new.next=cur1 or cur2    
        return dummy.next



    