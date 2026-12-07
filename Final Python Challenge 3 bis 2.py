def saisir(x, y, z):
    while x < y or x > z:
        x = int(input (f"Please type a number between {y} and {z}: "))
    return x

year = int(input("What year were you born?: "))
year = saisir(year, 1900, 2026)
month = int(input("What month were you born?: "))
month = saisir(month, 1, 12)

# Current date
current_year = 2026
current_month = 12

# Calculate
total_months = (current_year - year) * 12 + (current_month - month)
years = total_months // 12

# Print the result
print(f"You have been alive for {years} years, or {total_months} months!")