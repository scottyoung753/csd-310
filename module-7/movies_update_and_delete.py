# Scott Young
# CSD 310 - Module 7.2: Movies Update & Deletes
# File: movies_update_and_delete.py
# Description: Connects to MySQL to display, insert, update,
# and delete movie records.

import getpass
import mysql.connector
from mysql.connector import Error


def show_films(cursor, title):  
    """Display films with their directors, genres, and studios."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    cursor.execute("""
        SELECT
            film.film_name AS Name,
            film.film_director AS Director,
            genre.genre_name AS Genre,
            studio.studio_name AS Studio
        FROM film
        INNER JOIN genre ON film.genre_id = genre.genre_id
        INNER JOIN studio ON film.studio_id = studio.studio_id
        ORDER BY film.film_id
    """)

    films = cursor.fetchall()

    print(f"{'Name':<25} {'Director':<20} {'Genre':<15} {'Studio':<25}")
    print("-" * 85)

    for film in films:
            print(f"{film[0]:<25} {film[1]:<20} {film[2]:<15} {film[3]:<25}")


def main():
    """Connect to the movies database and run the assignment."""
    connection = None

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=getpass.getpass("MySQL root password: "),
            database="movies"
        )

        cursor = connection.cursor()
        show_films(cursor, "DISPLAYING FILMS")
        cursor.execute("""
            INSERT IGNORE INTO film
            (film_id, film_name, film_director, film_runtime, studio_id, genre_id)
            VALUES (8, 'Jurassic Park', 'Steven Spielberg', 127, 1, 3)
        """)

        connection.commit()

        show_films(cursor, "AFTER INSERTING JURASSIC PARK")
        cursor.execute("""
            UPDATE film
            SET genre_id = 4
            WHERE film_name = 'Alien'
        """)

        connection.commit()

        show_films(cursor, "AFTER UPDATING ALIEN TO HORROR")
        cursor.execute("""
            DELETE FROM film
            WHERE film_name = 'Gladiator'
        """)

        connection.commit()

        show_films(cursor, "AFTER DELETING GLADIATOR")
        cursor.close()

    except Error as exc:
        print(f"MySQL error: {exc}")

    finally:
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    main()