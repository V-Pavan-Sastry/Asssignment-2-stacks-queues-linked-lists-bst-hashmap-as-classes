class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Add a node at the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        """Add a node at the beginning of the list."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        """Delete the first node with the given value."""
        if not self.head:
            return  # List is empty

        # If the node to delete is the head
        if self.head.data == data:
            self.head = self.head.next
            return

        # Search for the node to delete
        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        # If the node was found, unlink it
        if current.next:
            current.next = current.next.next

    def display(self):
        """Print the linked list elements."""
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

ll = SinglyLinkedList()
ll.append(10)
ll.append(20)
ll.prepend(5)
ll.display()       # Output: 5 -> 10 -> 20 -> None

ll.delete(10)
ll.display()       # Output: 5 -> 20 -> None

ll.delete(5)
ll.display()       # Output: 20 -> None
