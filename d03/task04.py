def display_shared_peace_NP(db):
    
    prizes = db.prizes.find({"category": "peace"})

    results = []

    for prize in prizes:
        laureates = prize.get("laureates", [])
        
        if len(laureates) == 2:
            names = []
            nobel_year = prize.get("year", "")

            for laureate in laureates:
                laureate_id = laureate.get("id", "")
                
                laureate_doc = db.laureates.find_one({"id": laureate_id})
                
                if laureate_doc:
                    firstname = laureate_doc.get("firstname", "")
                    surname = laureate_doc.get("surname", "")
                    
                    if surname:
                        full_name = f"{firstname} {surname}"
                    else:
                        full_name = firstname
                else:
                    # firstname = laureate.get("firstname", "")
                    # surname = laureate.get("surname", "")
                    
                    if surname:
                        full_name = f"{firstname} {surname}"
                    else:
                        full_name = firstname
                
                names.append(full_name)

            names.sort()

            results.append((nobel_year, names))
            
    results.sort(key=lambda x: (x[0], x[1][0], x[1][1]))

    print(results)
    return results