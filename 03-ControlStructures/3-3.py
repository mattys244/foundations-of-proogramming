###
# Checking if discount is available
# The discount is available to children under 18,
# or 65 or older

age = int(input("wprowadz sowj wiek"))
if age < 18 or age > 65:
    print(f"edgible for discount")
else: 
    print(f"not edgible for discont")