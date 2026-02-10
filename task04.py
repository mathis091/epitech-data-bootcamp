class Athlete:
    def __init__(self, name, country, birthdate):
        self._name = name
        self._country = country
        self._birthdate = birthdate
        
        self._records = {}

    def add_record(self, championship_name, rank):
        if len(championship_name) == 0:
            raise ValueError("championship name cannot be empty")
        if rank < 1:
            raise ValueError("rank must be a integer")
        self._records[championship_name] = rank

    def print(self):
        print(f"My name is {self._name}, from {self._country}.")
        print(f"My birth date is {self._birthdate}.")
        if len(self._records) >= 1:
            print("My records are:")
            for championship, rank in sorted(self._records.items()):
                print(f"Rank {rank} at the {championship}")

    def setName(self, new_name):
        if len(new_name) == 0:
            raise ValueError("name cannot be empty")
        self._name = new_name

    def setCountry(self, new_country):
        if len(new_country) == 0:
            raise ValueError("country cannot be empty")
        self._country = new_country

    def setBirthdate(self, new_birthdate):
        if len(new_birthdate) == 0:
            raise ValueError("birthdate cannot be empty")
        self._birthdate = new_birthdate

class Competition:
    def __init__(self, name):
        self._name = name
        self._athletes = []

    def add_athlete(self, athlete):
        pass

    def exclude(self, athlete):
        pass

    def rank(self, rank):
        pass

    def print(self):
        pass

if __name__ == "__main__":
    athlete = Athlete("Leo Bellard", "Roumanie", "07-08-2007")
    athlete.add_record("Roi du caca", 1)
    athlete.add_record("Roi du caca", 10)
    athlete.print()
    athlete.setName([1,2,4])
    athlete.print()