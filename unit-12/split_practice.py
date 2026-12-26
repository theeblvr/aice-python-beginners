countries = "Nigeria, Ghana, Egypt, Rwanda, Kenya"
date = "26/12/2026"

# Split defined variables
countries_list = countries.split(",")
date_parts = date.split("/")

day = date_parts[0]
month = date_parts[1]
year = date_parts[2]

# Print results
print(countries_list)
print(f"Day: {day}, Month: {month}, Year: {year}")
