class User:
    def __init__(self, user_id, name, specialties, universityLocation, connection_ids, workplace, field, dateOfBirth):
        self.user_id = user_id
        self.name = name
        self.dateOfBirth = dateOfBirth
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
