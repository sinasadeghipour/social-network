import json  # For use with JSON files
from datetime import datetime  # Related to compute date
from btree import BTree  # Import BTree class

B_TREE_ORDER = 4  # Adjust 4 is better

# Define DataManager class
class DataManager:

    # Define constructor
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = {}
        self.b_tree = BTree(t=B_TREE_ORDER)
        self.load_data()

    # Define load_data function
    def load_data(self):  # Read data from JSON and transmit to B-Tree
        print(f"Loading data from file: {self.file_path}")

        try:  # If can open file
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data_list = json.load(f)
        except json.JSONDecodeError as e:  # If cannot parse JSON
            print("Failed to decode JSON:", e)
            return
        except FileNotFoundError as e:  # If file not found
            print("File not found:", e)
            return

        # Add every ID to B-Tree
        for record in data_list:
            key = record['id']  # Use ID as string
            self.data[key] = record
            self.b_tree.insert(key, key)
        print("Data loaded and B-Tree index created.")

    # Save data back to JSON file
    def save_data(self):
        try:
            print("Saving data to file...")
            with open(self.file_path, 'w', encoding='utf-8') as f:
                data_list = list(self.data.values())
                json.dump(data_list, f, ensure_ascii=False, indent=4)
            print("Changes saved to file.")
        except Exception as e:
            print("An error occurred while saving data:", e)

    # Define read_record function
    def read_record(self, record_id):
        if record_id in self.data:  # Exist
            return self.data[record_id]
        else:  # Not exist
            print(f"Record with ID {record_id} not found.")
            return None

    # Define update_record function
    def update_record(self, record_id, updated_fields):
        if record_id in self.data:
            # Update existing record with new values, preserving other fields
            self.data[record_id].update(updated_fields)
            print(f"Record with ID {record_id} updated.")
            self.save_data()
            return True  # Indicate success
        else:
            print(f"Record with ID {record_id} not found.")
            return False  # Indicate failure

    # Define delete_record function
    def delete_record(self, record_id):
        if record_id in self.data:
            # Remove the record from data
            del self.data[record_id]
            print(f"Record with ID {record_id} deleted.")
            # Remove key from B-Tree
            self.b_tree.delete(record_id)
            self.save_data()
            return True  # Indicate success
        else:
            print(f"Record with ID {record_id} not found.")
            return False  # Indicate failure

    # Define add_record function
    def add_record(self, new_record):
        key = new_record['id']  # Use ID as string
        if key in self.data:
            print(f"Record with ID {key} already exists.")
            return False  # Indicate failure
        self.data[key] = new_record
        self.b_tree.insert(key, key)
        print(f"Record with ID {key} added.")
        self.save_data()
        return True  # Indicate success

    # Define get_all_records function
    def get_all_records(self):
        return list(self.data.values())

    # Define sort_data function
    def sort_data(self, attribute, ascending=True):  # Based on attribute, order data
        valid_data = [record for record in self.data.values()]
        if attribute == 'name':
            sorted_data = sorted(valid_data, key=lambda x: x['name'], reverse=not ascending)
        elif attribute == 'dateOfBirth':
            sorted_data = sorted(valid_data, key=lambda x: datetime.strptime(x['dateOfBirth'], '%Y/%m/%d') if x.get('dateOfBirth') else datetime.max, reverse=not ascending)
        elif attribute == 'connections':
            sorted_data = sorted(valid_data, key=lambda x: len(x.get('connectionId', [])), reverse=not ascending)
        else:
            print("Invalid attribute for sorting.")  # Wrong attribute
            return []
        return sorted_data

    # Define display_table function
    def display_table(self, sorted_data, attribute):  # Show data based on attribute
        print(f"\nData sorted by {attribute}:\n")
        print(f"{'ID':<5} {'Name':<25} {'Date of Birth':<15} {'Connections':<12}")  # Fields
        print('-' * 60)
        for record in sorted_data:
            id_str = record.get('id', '')
            name = record.get('name', '')
            dob = record.get('dateOfBirth', '')
            connections = len(record.get('connectionId', []))
            print(f"{id_str:<5} {name:<25} {dob:<15} {connections:<12}")  # Print a new line of data
        print('\n')
