class SocialGraph:
    def __init__(self):
        self.graph = {}

    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = []
        else:
            print("User already exists!")

    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as file:
                lines = file.readlines()

            mode = None
            for line in lines:
                line = line.strip()

                if line == "# Users":
                    mode = "users"
                    continue
                elif line == "# Friendships":
                    mode = "friends"
                    continue

                if line:
                    if mode == "users":
                        self.add_user(line)
                    elif mode == "friends":
                        user1, user2 = line.split(',')
                        self.add_friendship(user1, user2)

            print("Data loaded successfully!")

        except FileNotFoundError:
            print("File not found!")

    def save_to_file(self, filename):
        with open(filename, 'w') as file:
            file.write("# Users\n")
            for user in self.graph:
                file.write(user + "\n")

            file.write("\n# Friendships\n")

            written = set()
            for user in self.graph:
                for friend in self.graph[user]:
                    if (friend, user) not in written:
                        file.write(f"{user},{friend}\n")
                        written.add((user, friend))

        print("Data saved successfully!")

    def add_friendship(self, user1, user2):
        if user1 not in self.graph:
            self.add_user(user1)
        if user2 not in self.graph:
            self.add_user(user2)

        if user2 not in self.graph[user1]:
            self.graph[user1].append(user2)
            self.graph[user2].append(user1)
        else:
            print("Friendship already exists!")
    
    def display(self):
        print("\nSocial Network:")
        for user in self.graph:
            print(user, "->", self.graph[user])

    def bfs(self, start):
        if start not in self.graph:
            print("User not found!")
            return

        visited = set()
        queue = [start]

        while queue:
            node = queue.pop(0)
            if node not in visited:
                print(node, end=" ")
                visited.add(node)
                queue.extend(self.graph[node])
        print()

    def mutual_friends(self, user1, user2):
        if user1 not in self.graph or user2 not in self.graph:
            return []
        return list(set(self.graph[user1]) & set(self.graph[user2]))

    def suggest_friends(self, user):
        if user not in self.graph:
            return []

        suggestions = set()
        for friend in self.graph[user]:
            for mutual in self.graph[friend]:
                if mutual != user and mutual not in self.graph[user]:
                    suggestions.add(mutual)

        return list(suggestions)

    def shortest_path(self, start, end):
        from collections import deque

        if start not in self.graph or end not in self.graph:
            return None

        queue = deque([[start]])
        visited = set()

        while queue:
            path = queue.popleft()
            node = path[-1]

            if node == end:
                return path

            if node not in visited:
                for neighbor in self.graph[node]:
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.append(new_path)
                visited.add(node)

        return None