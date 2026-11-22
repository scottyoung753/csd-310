"""CSD 310 Module 6.2 - Movies: Table Queries
Scott Young

Uses the existing MySQL `movies` database. Password is requested at run time,
so it is not written into a file uploaded to GitHub.
"""
import getpass
import mysql.connector
from mysql.connector import Error


def print_query(cursor, heading, sql):
    print('\n' + '=' * 60)
    print(heading)
    print('=' * 60)
    cursor.execute(sql)
    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()
    print(' | '.join(columns))
    print('-' * 60)
    if not rows:
        print('(No matching records)')
    for row in rows:
        print(' | '.join(str(item) if item is not None else 'NULL' for item in row))
    print(f'Total rows: {len(rows)}')


def main():
    connection = None
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=getpass.getpass('MySQL root password: '),
            database='movies',
        )
        cursor = connection.cursor()
        print('CSD 310 - Module 6.2: Movies Table Queries')
        print('Scott Young')

        print_query(cursor, 'Query 1: All studios', 'SELECT * FROM studio')
        print_query(cursor, 'Query 2: All genres', 'SELECT * FROM genre')
        print_query(cursor, 'Query 3: Film names with runtimes under two hours',
                    'SELECT film_name FROM film WHERE film_runtime < 120')
        print_query(cursor, 'Query 4: Film names and directors, grouped by director',
                    'SELECT film_director, film_name FROM film '
                    'GROUP BY film_director, film_name '
                    'ORDER BY film_director, film_name')

        cursor.close()
    except Error as exc:
        print(f'MySQL error: {exc}')
        print('Check that MySQL is running and that the `movies` database/tables exist.')
    finally:
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == '__main__':
    main()
