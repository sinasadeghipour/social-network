import json

class InputHandler:
    @staticmethod
    def get_user_input():
        user_data_input = input("Enter your user data in JSON format: ")

        try:
            users_data = json.loads(user_data_input)
        except json.JSONDecodeError:
            print("Invalid JSON Format.")
            return None

        return users_data
