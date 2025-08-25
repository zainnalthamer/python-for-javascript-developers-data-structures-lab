# Exercise 1: List and Indexing
def manage_students():
    students = ['Zainab', 'Zahra', 'Maryam']
    first_student = students[1]
    last_student = students[2]

    print(first_student)
    print(last_student)

manage_students()

# Exercise 2: Loop and String Concatenation
def combine_foods():
    foods = ('Pizza', 'Pasta', 'Sushi')
    meal = ''

    for food in foods:
        meal += ' ' + food
    
    print(meal)

combine_foods()

# Exercise 3: Slicing Tuples
def slice_foods():
    foods = ('Pizza', 'Pasta', 'Sushi')
    last_two_foods = foods[1:3]

    print(last_two_foods)

slice_foods()

# Exercise 4: Dictionaries and String Formatting
def hometown_info():
    home_town = {
    'city': 'Jid Hafs',
    'state': 'Capital Governorate',
    'population': 66588
    }

    home_town_message = f'I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}'

    print(home_town_message)

hometown_info()

# Exercise 5: Iterating Over Dictionary Items
def list_home_town_items():
    home_town = {
    'city': 'Jid Hafs',
    'state': 'Capital Governorate',
    'population': 66588
    }

    home_town_items = []

    for key, value in home_town.items():
        print(f'{key}: {value}')

list_home_town_items()