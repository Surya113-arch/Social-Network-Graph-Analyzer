from graph_operations import SocialGraph
from visualization import visualize

g = SocialGraph()

while True:
    print("\n===== SOCIAL NETWORK GRAPH ANALYZER =====")
    print("1. Add User")
    print("2. Add Friendship")
    print("3. Display Network")
    print("4. BFS Traversal")
    print("5. Find Mutual Friends")
    print("6. Suggest Friends")
    print("7. Shortest Path Between Users")
    print("8. Exit")
    print("9. Load Data")
    print("10. Save Data")
    print("11. Visualize Graph")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        user = input("Enter user name: ")
        g.add_user(user)
        print("User added successfully!")

    elif choice == "2":
        user1 = input("Enter first user: ")
        user2 = input("Enter second user: ")
        g.add_friendship(user1, user2)
        print("Friendship added successfully!")

    elif choice == "3":
        g.display()

    elif choice == "4":
        start = input("Enter starting user: ")
        print("BFS Traversal:")
        g.bfs(start)

    elif choice == "5":
        user1 = input("Enter first user: ")
        user2 = input("Enter second user: ")
        mutual = g.mutual_friends(user1, user2)
        print("Mutual Friends:", mutual)

    elif choice == "6":
        user = input("Enter user name: ")
        suggestions = g.suggest_friends(user)
        print("Suggested Friends:", suggestions)

    elif choice == "7":
        start = input("Enter start user: ")
        end = input("Enter end user: ")
        path = g.shortest_path(start, end)
        print("Shortest Path:", path)

    elif choice == "8":
        print("Exiting program...")
        break
    
    elif choice == "9":
        g.load_from_file("data.txt")

    elif choice == "10":
        g.save_to_file("data.txt")
    
    elif choice == "11":
        visualize(g.graph)
    else:
        print("Invalid choice! Please try again.")