# A list of city names
cities = ["mumbai", "new york", "paris"]

# A list of countries corresponding to each city
countries = ["india", "usa", "france"]

# zip() combines elements from both lists position by position
z = zip(cities, countries)

# Print the zip object (it does not show the actual pairs yet)
print(z)

# Loop through the zip object to get each pair
for a in z:
    print(a)

# Dictionary comprehension:
# For each city and country pair, create a key-value pair
d = {city: country for city, country in zip(cities, countries)}

# Print the resulting dictionary
print(d)
