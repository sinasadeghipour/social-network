class OutputHandler:
    @staticmethod
    def display_suggestions(user_id, suggestions):
        print(f"Suggestions for ID({user_id}):")
        for i, suggestion in enumerate(suggestions, 1):
            name, user_id, distance, common_specialties, workplace, field, university_location, score, score_details = suggestion
            print(f"{i}. {name} (ID: {user_id})")
            print(f"   Workplace: {workplace}, Field: {field}, University: {university_location}")
            print(f"   Score: {score}")
            if score_details:
                print("   ** Score breakdown **")
                for detail in score_details:
                    print(f"   - {detail}")
                print("   *********************")
