class Athlete:
    def __init__(self, name, country, birthdate):
        self._name = name
        self._country = country
        self._birthdate = birthdate
        
        self._records = {"Roi des Alpes": 1, "Roi des Pyrénées": 2, "Roi des Apennins": 3}

    def add_record(self, championship_name, rank):
        if len(championship_name) == 0:
            raise ValueError("championship name cannot be empty")
        if rank < 1:
            raise ValueError("rank must be a integer")
        self._records[championship_name] = rank

    def print(self):
        print(f"My name is {self._name}, from {self._country}.")
        print(f"My birthdate is {self._birthdate}.")
        if not len(self._records) == 0:
            print("My records are:")
            for championship, rank in sorted(self._records.items()):
                print(f"Rank {rank} at the {championship}")

    def setName(self, new_name: str):
        if len(new_name) == 0:
            raise ValueError("name cannot be empty")
        self._name = new_name

    def setCountry(self, new_country):
        pass

    def setBirthdate(self, new_birthdate):
        pass

if __name__ == "__main__":
    athlete = Athlete("Leo Bellard", "Roumanie", "07-08-2007")
    athlete.add_record("Roi du caca", 1)
    athlete.add_record("Roi du caca", 10)
    athlete.print()
    athlete.setName([1,2,4])
    athlete.print()