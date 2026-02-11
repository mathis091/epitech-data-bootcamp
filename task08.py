from abc import ABC, abstractmethod

class Athlete(ABC):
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

    @abstractmethod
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
        if not isinstance(athlete, Athlete):
            raise TypeError("athlete must be an instance of Athlete")
        if not athlete in self._athletes:
            self._athletes.append(athlete)

    def exclude(self, athlete):
        if athlete in self._athletes:
            self._athletes.remove(athlete)

    def rank(self, athlete, rank):
        if athlete not in self._athletes:
            raise ValueError("athlete must be engaged in the competition")
        if not rank.isdigit() or int(rank) < 1:
            raise ValueError("rank must be an integer >= 1")
        
        athlete.add_record(self._name, rank)

    def print(self):
        if len(self._athletes) == 0:
            print(f"The {self._name} has no athlete.")
        else:
            print(f"{len(self._athletes)} athlete(s) engaged in the {self._name}:")
            for athlete in sorted(self._athletes, key=lambda a: a._name):
                print(f"{athlete._name} ({athlete._birthdate}) from {athlete._country}")

    def get_ranking(self):
        ranked_athletes = []
        for athlete in self._athletes:
            if self._name in athlete._records:
                ranked_athletes.append((athlete, athlete._records[self._name]))

        if len(ranked_athletes) == 0:
            print(f"The {self._name} has no ranking yet.")
        else:
            ranked_athletes.sort(key=lambda x: (x[1], x[0]._name))

            print(f"The {self._name} ranking are:")
            for athlete, rank in ranked_athletes:
                print(f"Rank {rank}: {athlete._name} from {athlete._country} ({athlete._birthdate})")

class SoccerAthlete(Athlete):
    def __init__(self, name, country, birthdate, team, post):
        super().__init__(name, country, birthdate)
        self.team = team
        self.post = post
    
    def print(self):
        super().print()
        print(f"As a soccer player: I am {self.post} at {self.team}")

class FighterAthlete(Athlete):
    def __init__(self, name, country, birthdate, wins=0, draws=0, loss=0):
        super().__init__(name, country, birthdate)
        self.wins = wins
        self.draws = draws
        self.loss = loss

    def print(self):
        super().print()
        print(f"As a fighter athlete: I have {self.wins} wins, {self.draws} draws, {self.loss} loss.")
        

class MMAFighterAthlete(FighterAthlete):
    def __init__(self, name, country, birthdate, wins=0, draws=0, loss=0, organizations=None):
        super().__init__(name, country, birthdate, wins, draws, loss)
        self.organizations = organizations if organizations is not None else []
    
    def print(self):
        Athlete.print(self)
        orgs = ", ".join(self.organizations)
        print(f"As a MMA fighter athlete: I have {self.wins} wins, {self.draws} draws, {self.loss} loss. I fight in the organizations: [{orgs}].")

def sort_athletes(athletes):
    def calculate_points(athlete):
        total_points = 0

        for championship, rank in athlete._records.items():
            if rank == 1:
                total_points += 10
            elif rank == 2:
                total_points += 8
            elif rank == 3:
                total_points += 6
            elif rank == 4 or rank == 5:
                total_points += 4

        if isinstance(athlete, FighterAthlete):
            total_points += athlete.wins

        return total_points
    
    sorted_athletes = sorted(athletes, key=lambda a: (-calculate_points(a), a._name))

    for athlete in sorted_athletes:
        points = calculate_points(athlete)
        print(f"{athlete._name}: {points} points")

if __name__ == "__main__":
    # athlete = Athlete("Leo Bellard", "Roumanie", "07-08-2007")
    # pon = Athlete("Pon Pon", "Bora Bora", "01-01-2000")
    # competition = Competition("EWC")
    # competition.add_athlete(pon)
    # competition.add_athlete(athlete)
    # pon.add_record("EWC", 1)
    # pon.add_record("WC", 1)
    # athlete.add_record("EWC", 1)
    # competition.print()
    # competition.get_ranking()
    zeb = MMAFighterAthlete("Zeb", "USA", "01-01-1990", wins=10, draws=2, loss=3, organizations=["UFC", "Bellator"])
    mcgregor = FighterAthlete("Conor McGregor", "Ireland", "14-07-1988", wins=22, draws=0, loss=6)
    khabib = FighterAthlete("Khabib Nurmagomedov", "Russia", "20-09-1988", wins=22, draws=0, loss=0)
    zeb.print()
    sort_athletes([zeb, mcgregor, khabib])