print("Welcome to my Pythron program!")

pages=input("How many pages have you read today? ")

try:
    pages=float(pages)
except ValueError:
    print("Please enter a valid number.")
    exit()

weekly_pages= pages*7

print(f"You will read about {weekly_pages:.0f} pages this week.")

try:
    pages= float(pages)
except ValueError:
    print("Please enter a valid number.")
    exit()

