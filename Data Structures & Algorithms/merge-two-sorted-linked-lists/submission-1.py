# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if (list2 == None) or (list1 != None and list2 != None and list1.val < list2.val):
            head = list1
            node1 = list1.next if list1 != None else None
            node2 = list2
        else:
            head = list2
            node1 = list1
            node2 = list2.next if list2 != None else None
        
        node = head

        while (node1 != None and node2 != None):
            if node1.val < node2.val:
                node.next = node1
                node1 = node1.next
            else:
                node.next = node2
                node2 = node2.next
            
            node = node.next
        
        while (node1 != None):
            node.next = node1
            node1 = node1.next
            node = node.next

        
        while (node2 != None):
            node.next = node2
            node2 = node2.next
            node = node.next

        return head
