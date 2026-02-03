class ListNode:
    def __init__(self, x, n=None):
        self.val = x
        self.next = n


def list_to_link_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for x in arr[1:]:
        current.next = ListNode(x)
        current = current.next
    return head


def link_list_to_list(head):
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result
