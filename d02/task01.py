class Athlete:
    def __init__(self, name, country, birthdate):
        self.name = name
        self.country = country
        self.birthdate = birthdate
        
        self.records = {}

    def add_record(self, championship_name, rank):
        if len(championship_name) == 0:
            raise ValueError("championship name cannot be empty")
        if rank < 1:
            raise ValueError("rank must be a integer")
        self.records[championship_name] = rank

    def print(self):
        print(f"My name is {self.name}, from {self.country}.")
        print(f"My birth date is {self.birthdate}.")
        if len(self.records) >= 1:
            print("My records are:")
            for championship, rank in sorted(self.records.items()):
                print(f"Rank {rank} at the {championship}")

if __name__ == "__main__":
    athlete = Athlete("Leo Bellard", "Roumanie", "07-08-2007")
    athlete.add_record("Roi du caca", 1)
    athlete.add_record("Roi du caca", 10)
    athlete.print()