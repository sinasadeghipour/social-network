from data_manager import DataManager
from social_network import SocialNetwork
from user import User

class NetworkManager:
    def __init__(self, data_file):
        self.data_manager = DataManager(data_file)
        self.network = SocialNetwork()
        self.setup_network()

    def setup_network(self):
        all_records = self.data_manager.get_all_records()
        # First, add all users without connections
        for record in all_records:
            user = User(
                user_id=record["id"],
                name=record["name"],
                dateOfBirth=record.get("dateOfBirth", ""),
                specialties=record.get("specialties", []),
                universityLocation=record.get("universityLocation", ""),
                connection_ids=record.get("connectionId", []),
                workplace=record.get("workplace", ""),
                field=record.get("field", "")
            )
            self.network.add_user(user, add_connections=False)

        # Now, establish the connections
        for user in self.network.users.values():
            self.network.add_user_connections(user)

    def add_user(self, user_data):
        user = User(
            user_id=user_data["id"],
            name=user_data["name"],
            dateOfBirth=user_data.get("dateOfBirth", ""),
            specialties=user_data.get("specialties", []),
            universityLocation=user_data.get("universityLocation", ""),
            connection_ids=user_data.get("connectionId", []),
            workplace=user_data.get("workplace", ""),
            field=user_data.get("field", "")
        )
        # Add to data manager and network
        if self.data_manager.add_record(user_data):
            self.network.add_user(user)
            print(f"User {user.name} has been added successfully!")
        else:
            print(f"Failed to add user {user.user_id}. ID might already exist.")

    def update_user(self, user_id, updated_data):
        if self.data_manager.update_record(user_id, updated_data):
            # Recreate the User object with updated data
            updated_user_data = self.data_manager.read_record(user_id)
            user = User(
                user_id=updated_user_data["id"],
                name=updated_user_data["name"],
                dateOfBirth=updated_user_data.get("dateOfBirth", ""),
                specialties=updated_user_data.get("specialties", []),
                universityLocation=updated_user_data.get("universityLocation", ""),
                connection_ids=updated_user_data.get("connectionId", []),
                workplace=updated_user_data.get("workplace", ""),
                field=updated_user_data.get("field", "")
            )
            self.network.update_user(user)
            print(f"User {user.name}'s information has been updated successfully!")
        else:
            print("User not found!")

    def delete_user(self, user_id):
        if user_id in self.network.users:
            # Remove user from the network
            self.network.remove_user(user_id)
            # Remove user from data manager
            if self.data_manager.delete_record(user_id):
                print(f"User {user_id} has been deleted from data storage.")
            else:
                print(f"Failed to delete user {user_id} from data storage.")
            return True
        else:
            print("User not found in the network.")
            return False

    def get_user(self, user_id):
        if user_id in self.network.users:
            return self.network.users[user_id]
        else:
            return None

    def get_suggestions(self, user_id, weights=None, show_score_details=False):
        return self.network.suggest_connections(user_id, weights=weights, show_score_details=show_score_details)

    def get_top_users_by_degree(self):
        return self.network.graph.top_vertices_by_degree(top_n=10)

    def get_bottom_users_by_degree(self):
        return self.network.graph.bottom_vertices_by_degree(bottom_n=10)

    def add_connection(self, user_id1, user_id2):
        if self.network.add_connection(user_id1, user_id2):
            # Update the users' connection lists in DataManager
            user1_data = self.data_manager.read_record(user_id1)
            user2_data = self.data_manager.read_record(user_id2)

            if user2_data and user1_data and (user_id1 != user_id2):
                if user_id2 not in user1_data['connectionId']:
                    user1_data['connectionId'].append(user_id2)
                if user_id1 not in user2_data['connectionId']:
                    user2_data['connectionId'].append(user_id1)

                self.data_manager.update_record(user_id1, {'connectionId': user1_data['connectionId']})
                self.data_manager.update_record(user_id2, {'connectionId': user2_data['connectionId']})

                return True
        else:
            print("Failed to add connection. One or both users may not exist.")
        return False

    def delete_connection(self, user_id1, user_id2):
        if self.network.delete_connection(user_id1, user_id2):
            # Update the users' connection lists in DataManager
            user1_data = self.data_manager.read_record(user_id1)
            user2_data = self.data_manager.read_record(user_id2)

            if user2_data and user1_data:
                if user_id2 in user1_data['connectionId']:
                    user1_data['connectionId'].remove(user_id2)
                if user_id1 in user2_data['connectionId']:
                    user2_data['connectionId'].remove(user_id1)

                self.data_manager.update_record(user_id1, {'connectionId': user1_data['connectionId']})
                self.data_manager.update_record(user_id2, {'connectionId': user2_data['connectionId']})

                return True
        else:
            print("Failed to delete connection. One or both users may not exist or are not connected.")
        return False
