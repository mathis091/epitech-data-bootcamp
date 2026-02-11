from abc import ABC, abstractmethod
from task06 import *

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
    zeb = MMAFighterAthlete("Zeb", "USA", "01-01-1990", wins=3, draws=2, loss=3, organizations=["UFC", "Bellator"])
    mcgregor = FighterAthlete("Conor McGregor", "Ireland", "14-07-1988", wins=8, draws=0, loss=6)
    # khabib = FighterAthlete("Khabib Nurmagomedov", "Russia", "20-09-1988", wins=22, draws=0, loss=0)
    # sort_athletes([zeb, mcgregor, khabib])

    khabib = FighterAthlete("Khabib Nurmagomedov", "Russia", "20-09-1988", wins=3)
    khabib.add_record("UFC", 2)  # +10 points
    # khabib.add_record("WSOF", 1)  # +10 points

    sort_athletes([zeb, mcgregor, khabib])