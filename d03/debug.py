from task02 import Prize

for prize in Prize.objects(category="physics"):  # type: ignore
    print(prize.year, prize.category)