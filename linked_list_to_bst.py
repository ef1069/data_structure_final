class Node:
    def __init__(self, value, next = None):
        self.value = value
        self.next = next
    
class TreeNode:
    def __init__(self, value, left = None, right = None):
        self.value = value
        self.left = left
        self.right = right
    
class Tree:
    def __init__(self, root = None):
        self.root = root
        
    def print_tree(self, node = None, level = 0, side = "Root"):
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("empty tree")
                    return
            else:
                return
                
        print(f"{'  ' * level}{side}: {node.value}")
        self.print_tree(node.left, level+1, "Left")
        self.print_tree(node.right, level +1, "Right")
    
def make_linked_list(values):
    head = None
    tail = None
    
    for value in values:
        node = Node(value)
        
        if head is None:
            head = node
        else:
            tail.next = node
    
        tail = node
        
    return head

def sorted_list_to_bst(head):
    size = 0 
    current = head
    while current is not None:
        size += 1
        current = current.next
        
    cursor = head
    
    def build(count):
        nonlocal cursor
        
        if count == 0:
            return None
        
        left_count = count // 2
        left = build(left_count)
        
        root = TreeNode(cursor.value)
        cursor = cursor.next
        
        root.left = left
        root.right = build(count - left_count - 1)
        return root
    
    return build(size)

def main():
    list_1 = make_linked_list([])
    list_2 = make_linked_list([-10,-5,0,5,9])
    list_3 = make_linked_list([2, 2, 4])
    tree_1= Tree(sorted_list_to_bst(list_1))
    tree_2= Tree(sorted_list_to_bst(list_2))
    tree_3= Tree(sorted_list_to_bst(list_3))
    tree_1.print_tree() # empty tree
    tree_2.print_tree() # tree = [0, -5, 5, -10, 9]
    tree_3.print_tree() # tree = [2, 2, 4]

main()

# empty linked list = [] empty tree
# expected sorted linked list = [-10, -5, 0, 5, 9] tree = [0, -5, 5, -10, 9]
# sorted linked list with duplicates = [2, 2, 4]