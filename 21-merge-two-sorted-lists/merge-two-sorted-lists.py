# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        
        dummy: ListNode = ListNode()

        current: ListNode = dummy

        if not list1:
            return list2
        elif not list2:
            return list1
        elif not list1 or not list2:
            return None

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            
            current = current.next
        
        if not list1:
            current.next = list2
        else:
            current.next = list1

        return dummy.next

        

# run a loop on list one 
    #check first element of List 1 
        
        #check all elements of list 2
            #if the number is equal or smaller than element of list 1 first put the list lsit1 and then list2 number  
            #continue

#return the new list