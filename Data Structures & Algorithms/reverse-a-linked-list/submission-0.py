# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None: ## empty or 1-size list
            return head
        
        fir_ptr = head
        sec_ptr = head.next
        thi_ptr = head.next.next

        sec_ptr.next = fir_ptr

        while thi_ptr is not None:
            fir_ptr = sec_ptr
            sec_ptr = thi_ptr
            thi_ptr = thi_ptr.next

            sec_ptr.next = fir_ptr
            
        head.next = None
        head = sec_ptr
    
        return head
        
