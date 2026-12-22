database = {
            "france":"paris",
            "italy":"rome",
            "ireland":"dublin",
            "england":"london",
            "america":"washington"
            }
new_database = {}

for k,v in database.items():
    new_database [k.upper()] = v.upper()

while True:

    print ("1.view all countries")
    print("2.view all capitals")
    print("3.get specific capital")
    print("4.delete")
    print("5.exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        print(new_database.keys())
    if choice == 2:
        print(new_database.values())
    if choice == 3:
        specific_capital = input("which countries capital do you want?: ").upper()
        print(new_database.get(specific_capital))
    if choice == 4:
        deletecountry = input("which country would you like to delete from the list: ").upper()
        del new_database[deletecountry]






