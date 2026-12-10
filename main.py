import os
import smtplib
import random
from datetime import datetime
from pathlib import Path

import pandas

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BASE_DIR = Path(__file__).parent

my_email = os.getenv("MY_EMAIL")
password = os.getenv("MY_PASSWORD")

today = datetime.now()
today_tuple = (today.month, today.day)

data = pandas.read_csv(BASE_DIR / "birthdays.csv")

birthday_dict = {
    (row["month"], row["day"]): row for (_, row) in data.iterrows()
}

if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = BASE_DIR / "letter_templates" / f"letter_{random.randint(1, 3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(my_email, password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=birthday_person["email"],
            msg=f"Subject:Happy Birthday!\n\n{contents}",
        )
    print(f"Sent birthday email to {birthday_person['name']}")
else:
    print("No birthdays today.")
