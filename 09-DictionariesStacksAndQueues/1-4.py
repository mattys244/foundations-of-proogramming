# Create the initial dictionary
person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming", "excursions"],
    "married": True,
    "phone": {"landline": "123444321", "mobile": "777888999"}
}

# 1. Display name
print("Name:", person["name"])

# 2. Display hobby
print("Hobby:", person["hobby"])

# 3. Display the entire contents of the dictionary
print("Initial dictionary:", person)

# 4. Change surname to 'Nowak'
person["surname"] = "Nowak"

# 5. Change person's marriage status
person["married"] = not person["married"]

# 6. Add gender: 'male'
person["gender"] = "male"

# 7. Add a new hobby: 'bicycle'
person["hobby"].append("bicycle")

# 8. Add work phone to existing phones: '313131444'
person["phone"]["work"] = "313131444"

# 9. Display the entire contents by iterating over dictionary items
print("\nUpdated dictionary contents:")
for key, value in person.items():
    print(f"{key}: {value}")
