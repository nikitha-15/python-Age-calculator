from datetime import datetime

class AgeCalculator():

    def __init__(self):
        self.birth = None
        self.today_date = datetime.today()

    def get_birth_date(self):
        while True:
            try:
                date = input("Enter your Birth date in the format mm-dd-yyyy")
                if date:
                    self.birth = datetime.strptime(date, "%m-%d-%Y")
                    break
            except ValueError:
                print("Invalid date")

    def calculate_age(self):
        try:

            today_date = datetime.today()
            print(f"Today's date is {today_date}")
            years = today_date.year - self.birth.year
            months = today_date.month - self.birth.month
            days = today_date.day - self.birth.day
        
            if days < 0:
                months -= 1
                prev_month = (today_date.month - 1) if today_date.month > 1 else 12
                days_in_prev_month = (datetime(today_date.year,prev_month % 12 + 1, 1 )- datetime(today_date.year, prev_month, 1)).days
                days += days_in_prev_month

            if months < 0:
                years -= 1
                months += 12
            return years, months, days

        except ValueError:
            print("ValueError")

    def display_age(self, years, months, days):
        print(f"You are {years} years {months} months {days} days old")


def main():
    try:
        user = AgeCalculator()
        user.get_birth_date()
        y,m,d = user.calculate_age()
        user.display_age(y,m,d)
    except ValueError as e:
        print(str(e))

if __name__ == '__main__':
    main()



