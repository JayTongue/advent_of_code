import requests
import os
from dotenv import load_dotenv

load_dotenv()
os.getenv('TOKEN')

year = input('YEAR: (Leave blank for stored year) ')
if year == '':
    year = '2026'

day = int(input('DAY: '))

response = requests.get(
    f"https://adventofcode.com/{year}/day/{day}/input",
    cookies={"session": os.environ["TOKEN"]},
    timeout=15,
)

with open(f"{year}/data/{day}.txt", "wb") as f:
    f.write(response.content)

print(f'Successfully pulled day {day} of {year}.')