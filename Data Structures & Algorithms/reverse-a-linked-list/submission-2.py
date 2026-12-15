# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        # brute force
        # walk through list O(n)
        # for each node, copy val into an array
        # walk backwards in the list and create a new linked list
        # to walk through its not too crazy
        #### Brute Force
        # vals = []
        # curr = head # to my understanding this sets it to the address at index 0 by default?
        # while curr:
        #     vals.append(curr.val)
        #     curr = curr.next

        # dummy_node = ListNode(0)
        # curr = dummy_node
        # for i in range(len(vals) - 1, -1, -1):
        #     curr.next = ListNode(vals[i])
        #     curr = curr.next

        # return dummy_node.next

        prev = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev


        

        
        

        
        

        