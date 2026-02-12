from mongoengine import *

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