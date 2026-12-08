# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head=ListNode(0)
        cur=head
        carry=0

        while l1 or l2 or carry:
            digitsum=carry
            if l1:
                digitsum +=l1.val
                l1=l1.next
            
            if l2:
                digitsum += l2.val
                l2= l2.next

            carry= digitsum // 10
            result=digitsum % 10

            cur.next=ListNode(result)
            cur=cur.next
        
        return head.next
        
