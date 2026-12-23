from datetime import date

def day_of_year(value):
    return date.fromisoformat(value).timetuple().tm_yday

if __name__ == '__main__': print(day_of_year(input()))
