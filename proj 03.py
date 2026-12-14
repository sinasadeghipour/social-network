import json
from collections import deque


class Vertex:
    def __init__(self, element):
        self.element = element

    def __repr__(self):
        return f"Vertex({self.element})"


class Edge:
    def __init__(self, u, v, element):
        self.u = u
        self.v = v
        self.element = element

    def __repr__(self):
        return f"Edge({self.u}, {self.v}, {self.element})"


class Graph:
    def __init__(self):
        self.vertices = []
        self.edges = []
        self.adj_list = {}

    def numVertices(self):
        return len(self.vertices)

    def vertices(self):
        return self.vertices

    def numEdges(self):
        return len(self.edges)

    def edges(self):
        return self.edges

    def getEdge(self, u, v):
        for edge in self.edges:
            if (edge.u == u and edge.v == v) or (edge.u == v and edge.v == u):
                return edge
        return None

    def endVertices(self, e):
        return (e.u, e.v)

    def opposite(self, v, e):
        if v == e.u:
            return e.v
        elif v == e.v:
            return e.u
        return None

    def outDegree(self, v):
        count = 0
        for edge in self.edges:
            if edge.u == v:
                count += 1
        return count

    def inDegree(self, v):
        count = 0
        for edge in self.edges:
            if edge.v == v:
                count += 1
        return count

    def outgoingEdges(self, v):
        return [edge for edge in self.edges if edge.u == v]

    def incomingEdges(self, v):
        return [edge for edge in self.edges if edge.v == v]

    def insertVertex(self, x):
        new_vertex = Vertex(x)
        self.vertices.append(new_vertex)
        self.adj_list[x] = []
        return new_vertex

    def insertEdge(self, u, v, x):
        new_edge = Edge(u, v, x)
        self.edges.append(new_edge)
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)
        return new_edge

    def removeVertex(self, v):
        self.vertices.remove(v)
        self.adj_list.pop(v)
        self.edges = [edge for edge in self.edges if edge.u != v and edge.v != v]

    def removeEdge(self, e):
        self.edges.remove(e)
        self.adj_list[e.u].remove(e.v)
        self.adj_list[e.v].remove(e.u)

    def bfs(self, start):
        distances = {vertex: float('inf') for vertex in self.adj_list}
        distances[start] = 0
        queue = deque([start])

        while queue:
            current = queue.popleft()
            for neighbor in self.adj_list[current]:
                if distances[neighbor] == float('inf'):
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances

    def top_vertices_by_degree(self, top_n=10):
        degree_count = [(vertex, self.inDegree(vertex) + self.outDegree(vertex)) for vertex in self.adj_list]
        degree_count.sort(key=lambda x: x[1], reverse=True)
        return degree_count[:top_n]

    def bottom_vertices_by_degree(self, bottom_n=10):
        degree_count = [(vertex, self.inDegree(vertex) + self.outDegree(vertex)) for vertex in self.adj_list]
        degree_count.sort(key=lambda x: x[1])
        return degree_count[:bottom_n]


class User:
    def __init__(self, user_id, name, specialties, universityLocation, connection_ids, workplace, field):
        self.user_id = user_id
        self.name = name
        self.specialties = set(specialties)
        self.universityLocation = universityLocation
        self.connection_ids = set(connection_ids)
        self.workplace = workplace
        self.field = field

    def get_specialties(self):
        return self.specialties

    def get_connections(self):
        return self.connection_ids

    def get_workplace(self):
        return self.workplace


class SocialNetwork:
    def __init__(self):
        self.graph = Graph()
        self.users = {}

    def add_user(self, user):
        vertex = self.graph.insertVertex(user.user_id)
        self.users[user.user_id] = user
        for connection_id in user.connection_ids:
            if connection_id in self.users:
                self.graph.insertEdge(user.user_id, connection_id, "connected")

    def suggest_connections(self, user_id, max_suggestions=20, weights=None, show_score_details=False):
        if user_id not in self.users:
            return []

        user = self.users[user_id]
        distances = self.graph.bfs(user_id)

        if weights is None:
            weights = {
                'specialties': 5,
                'workplace': 3,
                'university': 2,
                'distance': 10
            }

        suggested_users = []
        for other_user_id, distance in distances.items():
            if other_user_id != user_id and other_user_id not in user.connection_ids:
                other_user = self.users[other_user_id]
                common_specialties = len(user.specialties.intersection(other_user.specialties))

                score = 0
                score_details = []

                specialty_score = common_specialties * weights['specialties']
                score += specialty_score
                score_details.append(
                    f"Specialties match score: {common_specialties} * {weights['specialties']} = {specialty_score}")

                if user.workplace == other_user.workplace:
                    workplace_score = weights['workplace']
                    score += workplace_score
                    score_details.append(f"Workplace match score: {weights['workplace']}")

                if user.universityLocation == other_user.universityLocation:
                    university_score = weights['university']
                    score += university_score
                    score_details.append(f"University match score: {weights['university']}")

                max_distance = max(distances.values())
                distance_score = (max_distance - distance) * weights['distance']
                score += distance_score
                score_details.append(
                    f"Distance score: ({max_distance} - {distance}) * {weights['distance']} = {distance_score}")

                if self.graph.getEdge(user_id, other_user_id) is None:
                    suggested_users.append((
                        other_user.name,
                        other_user.user_id,
                        distance,
                        common_specialties,
                        other_user.workplace,
                        other_user.field,
                        other_user.universityLocation,
                        score,
                        score_details if show_score_details else None
                    ))

        suggested_users.sort(key=lambda x: x[7], reverse=True)

        return suggested_users[:max_suggestions]


class InputHandler:
    @staticmethod
    def get_user_input():
        user_data_input = input("Enter Your Input : ")

        try:
            users_data = json.loads(user_data_input)
        except json.JSONDecodeError:
            print("Invalid  JSON Format.")
            return

        return users_data


class OutputHandler:
    @staticmethod
    def display_suggestions(user_id, suggestions):
        print(f"Sugegestions for ID({user_id}):")
        for i, (name, user_id, _, _, workplace, field, university_location, score, score_details) in enumerate(
                suggestions, 1):
            print(
                f"{i} - {name} , workplace: {workplace}, field: {field}, university: {university_location}, {user_id}, score: {score}")
            if score_details:
                print("               **         ")
                print("        Score breakdown: ")
                for detail in score_details:
                    print(f"         - {detail}")
                print("               **         ")


class NetworkManager:
    def __init__(self):
        self.network = SocialNetwork()

    def setup_network(self, user_data):
        for user_data_item in user_data:
            user = User(user_data_item["id"], user_data_item["name"], user_data_item["specialties"],
                        user_data_item.get("universityLocation", ""), user_data_item["connectionId"],
                        user_data_item.get("workplace", ""), user_data_item.get("field", ""))
            self.network.add_user(user)

    def get_suggestions(self, user_id, weights=None, show_score_details=False):
        return self.network.suggest_connections(user_id, max_suggestions=20, weights=weights,
                                                show_score_details=show_score_details)

    def get_top_users(self):
        top_users = self.network.graph.top_vertices_by_degree(top_n=10)
        return top_users

    def get_bottom_users(self):
        bottom_users = self.network.graph.bottom_vertices_by_degree(bottom_n=10)
        return bottom_users


def main():
    user_data = InputHandler.get_user_input()
    if not user_data:
        return

    network_manager = NetworkManager()
    network_manager.setup_network(user_data)

    while True:
        print("\nWhat would you like to do? ")
        print("1. Give suggestions")
        print("2. Add a new user")
        print("3. Get information about a user")
        print("4. Update user information")
        print("5. 10 users with highest value")
        print("6. 10 user with less value")
        print("7. Exit")

        choice = input("Enter your choice (1/2/3/4/5/6/7/8): ")

        if choice == "1":
            user_id_to_suggest = input("What's your ID? ")

            print("Enter weights for each factor:")
            specialties_weight = int(input("Weight for common specialties (default 4): ") or 4)
            workplace_weight = int(input("Weight for workplace similarity (default 3): ") or 3)
            university_weight = int(input("Weight for university similarity (default 2): ") or 2)
            field_weight = int(input("Weight for field similarity (default 1): ") or 1)
            distance_weight = int(input("Weight for distance (default 5): ") or 5)

            weights = {
                'specialties': specialties_weight,
                'workplace': workplace_weight,
                'university': university_weight,
                'field': field_weight,
                'distance': distance_weight
            }

            show_score_details = input("Do you want to see the score breakdown? (yes/no): ").strip().lower() == "yes"
            suggestions = network_manager.get_suggestions(user_id_to_suggest, weights=weights,
                                                          show_score_details=show_score_details)
            OutputHandler.display_suggestions(user_id_to_suggest, suggestions)

        elif choice == "2":
            user_id = input("Enter the new user's ID: ")
            if user_id not in network_manager.network.users:
                name = input("Enter the new user's name: ")
                specialties = input("Enter the new user's specialties (comma-separated): ").split(',')
                connection_ids = input("Enter the new user's connection IDs (comma-separated): ").split(',')
                workplace = input("Enter the new user's workplace: ")
                field = input("Enter the new user's field: ")
                university = input("Enter the new user's university: ")

                new_user = User(user_id, name, specialties, university, connection_ids, workplace, field)
                network_manager.network.add_user(new_user)
                print(f"User {name} has been added successfully!")
            else:
                print(f"User {user_id} already exists!")

        elif choice == "3":
            user_id_to_info = input("Enter the user ID to get information: ")
            if user_id_to_info in network_manager.network.users:
                user = network_manager.network.users[user_id_to_info]
                print(f"User ID: {user.user_id}")
                print(f"Name: {user.name}")
                print(f"Specialties: {', '.join(user.specialties)}")
                print(f"Workplace: {user.workplace}")
                print(f"Field: {user.field}")
                print(f"Connections: {', '.join(user.connection_ids)}")
                print(f"University: {user.university}")
            else:
                print("User not found!")

        elif choice == "4":
            user_id_to_update = input("Enter the user ID to update: ")
            if user_id_to_update in network_manager.network.users:
                user = network_manager.network.users[user_id_to_update]
                print(f"Current Information for {user.name}:")
                print(f"Name: {user.name}")
                print(f"Specialties: {', '.join(user.specialties)}")
                print(f"Workplace: {user.workplace}")
                print(f"Field: {user.field}")
                print(f"University: {user.university}")
                name = input(f"Enter new name (current: {user.name}): ")
                specialties = input(f"Enter new specialties (current: {', '.join(user.specialties)}): ").split(',')
                workplace = input(f"Enter new workplace (current: {user.workplace}): ")
                field = input(f"Enter new field (current: {user.field}): ")
                university_location = input(f"Enter new university (current: {user.university}): ")

                if name:
                    user.name = name
                if specialties:
                    user.specialties = set(specialties)
                if workplace:
                    user.workplace = workplace
                if field:
                    user.field = field
                if university_location:
                    user.universityLocation = university_location
                print(f"User {user.name}'s information has been updated successfully!")

            else:
                print("User not found!")

        elif choice == "5":
            top_users = network_manager.get_top_users()
            print("10 users with high value:")
            for i, (vertex, degree) in enumerate(top_users, 1):
                user = network_manager.network.users[vertex]
                print(f"{i}. {user.name} (ID: {user.user_id}) - {degree} connections")

        elif choice == "6":
            bottom_users = network_manager.get_bottom_users()
            print("10 user with less value:")
            for i, (vertex, degree) in enumerate(bottom_users, 1):
                user = network_manager.network.users[vertex]
                print(f"{i}. {user.name} (ID: {user.user_id}) - {degree} connections")

        elif choice == "7":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
