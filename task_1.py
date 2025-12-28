# Завдання 1. Однозв'язний список
# Реверсування, сортування, об'єднання


# Вузол однозв'язного списку
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Однозв'язний список
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")



# Реверсування однозв'язного списку

def reverse_linked_list(linked_list):
    prev = None
    current = linked_list.head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    linked_list.head = prev



# Сортування однозв'язного списку (Merge Sort)

def get_middle(head):
    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    return slow


def merge_sorted_lists(left, right):
    if not left:
        return right
    if not right:
        return left

    if left.data <= right.data:
        result = left
        result.next = merge_sorted_lists(left.next, right)
    else:
        result = right
        result.next = merge_sorted_lists(left, right.next)

    return result


def merge_sort(head):
    if not head or not head.next:
        return head

    middle = get_middle(head)
    right_half = middle.next
    middle.next = None

    left_sorted = merge_sort(head)
    right_sorted = merge_sort(right_half)

    return merge_sorted_lists(left_sorted, right_sorted)



# Об'єднання двох відсортованих списків

def merge_two_sorted_linked_lists(list1, list2):
    merged_list = LinkedList()
    merged_list.head = merge_sorted_lists(list1.head, list2.head)
    return merged_list



# Перевірка роботи (main)

if __name__ == "__main__":
    list1 = LinkedList()
    list1.append(3)
    list1.append(1)
    list1.append(5)

    list2 = LinkedList()
    list2.append(4)
    list2.append(2)
    list2.append(6)

    print("Початковий список 1:")
    list1.print_list()

    print("Початковий список 2:")
    list2.print_list()

    # Сортування
    list1.head = merge_sort(list1.head)
    list2.head = merge_sort(list2.head)

    print("\nВідсортований список 1:")
    list1.print_list()

    print("Відсортований список 2:")
    list2.print_list()

    # Об'єднання
    merged = merge_two_sorted_linked_lists(list1, list2)

    print("\nОб'єднаний відсортований список:")
    merged.print_list()

    # Реверсування
    reverse_linked_list(merged)
    print("\nРеверсований об'єднаний список:")
    merged.print_list()