# Get the DOB
year = int(input("What year were you born?: "))
month = int(input("What month were you born?: "))

# Current date
current_year = 2026
current_month = 12

# Calculate
total_months = (current_year - year) * 12 + (current_month - month)
years = total_months // 12

# Print the result
print(f"You have been alive for {years} years, or {total_months} months!")