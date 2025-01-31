import json  # For JSON operations
from network_manager import NetworkManager  # Import NetworkManager class
from user import User  # Import User class
from output_handler import OutputHandler  # Import OutputHandler class

def main():
    data_file = 'data.json'  # Ensure this file exists and contains your JSON data
    network_manager = NetworkManager(data_file)

    while True:
        print("\nWhat would you like to do? ")
        print("1. Give suggestions")
        print("2. Add a new user")
        print("3. Get information about a user")
        print("4. Update user information")
        print("5. Top 10 users with highest connections")
        print("6. Display users table")
        print("7. Add a connection between two users")
        print("8. Delete a connection between two users")
        print("9. Delete a user account")
        print("10. Give casual suggestions")
        print("11. Exit")

        choice = input("Enter your choice (1-11): ")

        if choice == "1":
            # Option 1: Give suggestions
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
            suggestions = network_manager.get_suggestions(user_id_to_suggest, weights=weights, show_score_details=show_score_details)
            OutputHandler.display_suggestions(user_id_to_suggest, suggestions)

        elif choice == "2":
            # Option 2: Add a new user (Sign-up)
            user_id = input("Enter the new user's ID: ")
            # Check if the user ID already exists
            if network_manager.get_user(user_id):
                print(f"User ID {user_id} is already used. Please choose a different ID.")
                continue  # Stop the process and inform the user

            name = input("Enter the new user's name: ")
            date_of_birth = input("Enter the new user's date of birth (YYYY/MM/DD): ")
            specialties = input("Enter the new user's specialties (comma-separated): ").split(',')
            workplace = input("Enter the new user's workplace: ")
            field = input("Enter the new user's field: ")

            new_user_data = {
                "id": user_id,
                "name": name,
                "dateOfBirth": date_of_birth,
                "specialties": specialties,
                "connectionId": [],  # No connections at sign-up
                "workplace": workplace,
                "field": field
            }

            network_manager.add_user(new_user_data)

        elif choice == "3":
            # Option 3: Get information about a user
            user_id_to_info = input("Enter the user ID to get information: ")
            user = network_manager.get_user(user_id_to_info)
            if user:
                print(f"User ID: {user.user_id}")
                print(f"Name: {user.name}")
                print(f"Date of Birth: {user.dateOfBirth}")
                print(f"Specialties: {', '.join(user.specialties)}")
                print(f"Workplace: {user.workplace}")
                print(f"Field: {user.field}")
                print(f"Connections: {', '.join(user.connection_ids)}")
            else:
                print("User not found!")

        elif choice == "4":
            # Option 4: Update user information
            user_id_to_update = input("Enter the user ID to update: ")
            user = network_manager.get_user(user_id_to_update)
            if user:
                print(f"Current Information for {user.name}:")
                print(f"Name: {user.name}")
                print(f"Date of Birth: {user.dateOfBirth}")
                print(f"Specialties: {', '.join(user.specialties)}")
                print(f"Workplace: {user.workplace}")
                print(f"Field: {user.field}")

                updated_data = {}
                name = input(f"Enter new name (or press Enter to keep current): ")
                date_of_birth = input(f"Enter new date of birth (YYYY/MM/DD, or press Enter to keep current): ")
                specialties = input(f"Enter new specialties (comma-separated, or press Enter to keep current): ")
                workplace = input(f"Enter new workplace (or press Enter to keep current): ")
                field = input(f"Enter new field (or press Enter to keep current): ")

                if name:
                    updated_data["name"] = name
                if date_of_birth:
                    updated_data["dateOfBirth"] = date_of_birth
                if specialties:
                    updated_data["specialties"] = specialties.split(',')
                if workplace:
                    updated_data["workplace"] = workplace
                if field:
                    updated_data["field"] = field

                network_manager.update_user(user_id_to_update, updated_data)
            else:
                print("User not found!")

        elif choice == "5":
            # Option 5: Top 10 users with highest connections
            top_users = network_manager.get_top_users_by_degree()
            print("Top 10 users by number of connected edges:")
            for i, (vertex, degree) in enumerate(top_users, 1):
                user = network_manager.get_user(vertex)
                if user:
                    print(f"{i}. {user.name} (ID: {user.user_id}) - {degree} connections")
                else:
                    print(f"{i}. User with ID {vertex} not found.")

        elif choice == "6":
            # Option 6: Display users table
            print("\nHow would you like to sort the users?")
            print("1. By name")
            print("2. By date of birth")
            print("3. By number of connections")
            sort_choice = input("Enter your choice (1/2/3): ")

            if sort_choice == "1":
                attribute = 'name'
            elif sort_choice == "2":
                attribute = 'dateOfBirth'
            elif sort_choice == "3":
                attribute = 'connections'
            else:
                print("Invalid choice. Sorting by name by default.")
                attribute = 'name'

            ascending = input("Sort in ascending order? (yes/no): ").strip().lower() == "yes"

            # Retrieve sorted data from DataManager
            sorted_data = network_manager.data_manager.sort_data(attribute, ascending=ascending)
            # Use DataManager's display_table method to display the data
            network_manager.data_manager.display_table(sorted_data, attribute)

        elif choice == "7":
            # Option 7: Add a connection between two users
            user_id1 = input("Enter your user ID: ")
            user_id2 = input("Enter the other user's ID: ")

            success = network_manager.add_connection(user_id1, user_id2)
            if success :
                print(f"Connection added between User {user_id1} and User {user_id2}.")
            else:
                print("Failed to add connection. Please ensure both user IDs exist and are valid.")

        elif choice == "8":
            # Option 8: Delete a connection between two users
            user_id1 = input("Enter your user ID: ")
            user_id2 = input("Enter the other user's ID: ")

            success = network_manager.delete_connection(user_id1, user_id2)
            if success:
                print(f"Connection deleted between User {user_id1} and User {user_id2}.")
            else:
                print("Failed to delete connection. Please ensure both user IDs exist and are valid.")

        elif choice == "9":
            # Option 9: Delete a user account
            user_id_to_delete = input("Enter the user ID to delete: ")
            user = network_manager.get_user(user_id_to_delete)
            if user:
                confirm = input(f"Are you sure you want to delete User {user_id_to_delete}? This action cannot be undone. (yes/no): ").strip().lower()
                if confirm == "yes":
                    # First, delete all connections of the user
                    connections_to_remove = list(user.connection_ids)
                    for connection_id in connections_to_remove:
                        network_manager.delete_connection(user_id_to_delete, connection_id)
                    # Then, delete the user account
                    success = network_manager.delete_user(user_id_to_delete)
                    if success:
                        print(f"User {user_id_to_delete} has been deleted successfully.")
                    else:
                        print("Failed to delete user. Please ensure the user ID exists.")
                else:
                    print("User deletion canceled.")
            else:
                print("User not found!")

        elif choice == "10":
            # New option: Give casual suggestions
            user_id_to_suggest = input("What's your ID? ")

            suggestions = network_manager.get_casual_suggestions(user_id_to_suggest)
            if suggestions:
                OutputHandler.display_suggestions(user_id_to_suggest, suggestions)
            else:
                print("No suggestions available.")

        elif choice == "11":
            # Option 10: Exit
            print("Exiting program.")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
