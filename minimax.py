class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = []


def create_tree():
    print("\n--- Minimax Tree Creation ---")
    print("Enter node value (or 'done' to finish this branch):")
    value = input()

    if value.lower() == 'done':
        return None

    node = Node(float(value))

    while True:
        print(f"\nAdd child to node with value {node.value}? (yes/no):")
        choice = input().lower()
        if choice != 'yes':
            break

        child = create_tree()
        if child:
            node.children.append(child)

    return node


def minimax(node, depth, maximizing_player):
    if len(node.children) == 0:
        return node.value

    if maximizing_player:
        max_eval = float('-inf')
        for child in node.children:
            eval = minimax(child, depth + 1, False)
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = float('inf')
        for child in node.children:
            eval = minimax(child, depth + 1, True)
            min_eval = min(min_eval, eval)
        return min_eval


def print_tree(node, level=0):
    if node is None:
        return
    print("  " * level + f"└─ {node.value}")
    for child in node.children:
        print_tree(child, level + 1)


def main():
    print("Welcome to Minimax Calculator!")
    print("Let's create the game tree...")

    try:
        root = create_tree()
        if root is None:
            print("Error: Empty tree. Please provide at least one node.")
            return
        root = create_tree()

        print("\nYour tree structure:")
        print_tree(root)

        print("\nCalculating optimal value using Minimax...")
        result = minimax(root, 0, True)
        print(f"The optimal value is: {result}")
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    main()
