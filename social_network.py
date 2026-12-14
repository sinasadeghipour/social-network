from graph import Graph
from user import User

class SocialNetwork:
    def __init__(self):
        self.graph = Graph()
        self.users = {}

    def add_user(self, user, add_connections=True):
        if user.user_id not in self.users:
            self.graph.insertVertex(user.user_id)
            self.users[user.user_id] = user
            if add_connections:
                self.add_user_connections(user)
        else:
            print(f"User {user.user_id} already exists.")

    def add_user_connections(self, user):
        for connection_id in user.connection_ids:
            if connection_id in self.users:
                if not self.graph.getEdge(user.user_id, connection_id):
                    self.graph.insertEdge(user.user_id, connection_id, "connected")
            else:
                # Optionally, log a warning or skip
                print(f"Warning: Connection ID {connection_id} for user {user.user_id} not found in the network.")

    def update_user(self, user):
        self.users[user.user_id] = user
        # Remove existing edges and re-add them to reflect any changes in connections
        self.graph.removeVertex(user.user_id)
        self.graph.insertVertex(user.user_id)
        self.add_user_connections(user)

    def remove_user(self, user_id):
        if user_id in self.users:
            user = self.users[user_id]
            # Remove connections from other users and the graph
            for connection_id in list(user.connection_ids):
                # Remove the connection from the other user's connection_ids
                if connection_id in self.users:
                    self.users[connection_id].connection_ids.discard(user_id)
                    # Remove the edge from the graph
                    edge = self.graph.getEdge(user_id, connection_id)
                    if edge:
                        self.graph.removeEdge(edge)
                else:
                    print(f"Warning: Connected user {connection_id} not found in the network.")
            # Remove the user from the graph and users dictionary
            self.graph.removeVertex(user_id)
            del self.users[user_id]
            print(f"User {user_id} has been removed from the network.")
        else:
            print(f"User {user_id} not found in the network.")

    def get_casual_suggestions(self, user_id, max_suggestions=20):
        if user_id not in self.users:
            print("User not found in the network.")
            return []

        user = self.users[user_id]
        direct_connections = user.connection_ids
        suggestions_set = set()

        # Step 1: Get friends of friends
        for friend_id in direct_connections:
            if friend_id in self.users:
                friend = self.users[friend_id]
                friends_of_friend = friend.connection_ids - direct_connections - {user_id}
                suggestions_set.update(friends_of_friend)

        # Convert set to list and limit to max_suggestions
        suggestions_list = list(suggestions_set)
        suggestions = []

        # Collect user information for suggestions
        for suggested_user_id in suggestions_list:
            if len(suggestions) >= max_suggestions:
                break
            suggested_user = self.users[suggested_user_id]
            suggestions.append((
                suggested_user.name,
                suggested_user.user_id,
                None,  # Distance is not relevant here
                None,  # Common specialties not calculated
                suggested_user.workplace,
                suggested_user.field,
                suggested_user.universityLocation,
                None,  # Score not calculated
                None   # Score details not provided
            ))

        # If we have less than max_suggestions, fill the rest using similarity-based suggestions
        if len(suggestions) < max_suggestions:
            remaining_slots = max_suggestions - len(suggestions)
            # Get similarity-based suggestions with default weights
            additional_suggestions = self.suggest_connections(
                user_id,
                max_suggestions=remaining_slots,
                weights=None,  # Use default weights
                show_score_details=False,
                exclude_ids=direct_connections.union({user_id}).union(suggestions_set)  # Exclude already suggested users
            )
            suggestions.extend(additional_suggestions)

        return suggestions

    def suggest_connections(self, user_id, max_suggestions=20, weights=None, show_score_details=False, exclude_ids=None):
        if user_id not in self.users:
            return []

        user = self.users[user_id]

        if exclude_ids is None:
            exclude_ids = user.connection_ids.union({user_id})

        distances = self.graph.bfs(user_id)

        suggested_users = []
        reachable_distances = [d for d in distances.values() if d != float('inf')]
        max_distance = max(reachable_distances) if reachable_distances else 1  # Avoid division by zero

        for other_user_id, distance in distances.items():
            if len(suggested_users) >= max_suggestions:
                break
            if other_user_id != user_id and other_user_id not in exclude_ids and distance != float('inf'):
                other_user = self.users[other_user_id]
                common_specialties = len(user.specialties.intersection(other_user.specialties))

                score = 0
                score_details = []

                specialty_score = common_specialties * weights['specialties']
                score += specialty_score
                if show_score_details:
                    score_details.append(f"Specialties match score: {common_specialties} * {weights['specialties']} = {specialty_score}")

                if user.workplace == other_user.workplace and user.workplace:
                    workplace_score = weights['workplace']
                    score += workplace_score
                    if show_score_details:
                        score_details.append(f"Workplace match score: {weights['workplace']}")

                if user.universityLocation == other_user.universityLocation and user.universityLocation:
                    university_score = weights['university']
                    score += university_score
                    if show_score_details:
                        score_details.append(f"University match score: {weights['university']}")

                if user.field == other_user.field and user.field:
                    field_score = weights['field']
                    score += field_score
                    if show_score_details:
                        score_details.append(f"Field match score: {weights['field']}")

                distance_score = ( 1 / distance ) * weights['distance']
                score += distance_score
                if show_score_details:
                    score_details.append(f"Distance score: (1 / {distance}) * {weights['distance']} = {distance_score}")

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

    def add_connection(self, user_id1, user_id2):
        if user_id1 in self.users and user_id2 in self.users:
            # Add edge in the graph if it doesn't already exist
            if not self.graph.getEdge(user_id1, user_id2):
                self.graph.insertEdge(user_id1, user_id2, "connected")
                # Update user objects
                self.users[user_id1].connection_ids.add(user_id2)
                self.users[user_id2].connection_ids.add(user_id1)
                return True
            else:
                print("Connection already exists.")
                return False
        else:
            print("One or both user IDs not found in the network.")
            return False

    def delete_connection(self, user_id1, user_id2):
        if user_id1 in self.users and user_id2 in self.users:
            # Remove edge from the graph if it exists
            edge = self.graph.getEdge(user_id1, user_id2)
            if edge:
                self.graph.removeEdge(edge)
                # Update user objects
                self.users[user_id1].connection_ids.discard(user_id2)
                self.users[user_id2].connection_ids.discard(user_id1)
                return True
            else:
                print("Connection does not exist.")
                return False
        else:
            print("One or both user IDs not found in the network.")
            return False
