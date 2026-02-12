from mongoengine import *
from task00 import get_db

connect('nobel_database', host='localhost', port=27017)

class Prize(Document):
    meta = {"collection": "prizes", 'strict': False}

    year = StringField()
    category = StringField()
    laureates = ListField(DictField())

class Laureate(Document):
    meta = {"collection": "laureates"}

    id = StringField()
    firstname = StringField()
    surname = StringField()
    born = StringField()
    died = StringField()
    bornCountry = StringField()
    bornCity = StringField()
    diedCountry = StringField()
    diedCity = StringField()

class Country(Document):
    meta = {"collection": "countries"}

    country = StringField()
    code = StringField()

def display_categories(db):
    categories = db.prizes.distinct("category")
    categories_sorted = sorted(categories, key=lambda x: x.lower())
    print(categories_sorted)
    return categories_sorted

def display_laureates(db):
    laureates = db.laureates.find()

    full_names = []

    for laureate in laureates:
        firstname = laureate.get('firstname', '')
        surname = laureate.get('surname', '')

        if surname:
            full_name = f"{firstname} {surname}"
        else:
            full_name = f"{firstname}"
        
        full_names.append(full_name)

    full_names_sorted = sorted(full_names, key=lambda x: x.lower())
    print(full_names_sorted)
    return full_names_sorted

def display_countries(db):
    countries = db.countries.find()

    countries_codes = []

    for country in countries:
        name = country.get('name', '')
        code = country.get('code', '')

        countries_codes.append((name, code))

    sorted_countries_codes = sorted(countries_codes, key=lambda x: x[0].lower())

    print(sorted_countries_codes)
    return sorted_countries_codes