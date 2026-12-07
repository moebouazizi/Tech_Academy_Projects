#get the DOB
year = int(input("What year were you born?: "))
month = int(input("What month were you born?: "))

#this year
current_year = 2026
current_month = 12

#calculate
total_months = (current_year - year) * 12 + (current_month - month)
years = total_months // 12
months = total_months % 12

#print the result
print(f"You have been alive for {years} years and {months} months!")