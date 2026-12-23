from datetime import date
import calendar

def day_and_month(value):
    d = date.fromisoformat(value)
    return f'{d.day} {calendar.month_abbr[d.month].lower()}'

if __name__ == '__main__': print(day_and_month(input()))
