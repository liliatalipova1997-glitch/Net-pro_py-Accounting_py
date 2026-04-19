from datetime import datetime
from application.salary import *
from application.db.people import *


if __name__ == '__main__':
    print(f'Now date: {datetime.now()}')
    calculate_salary()
    get_employees()