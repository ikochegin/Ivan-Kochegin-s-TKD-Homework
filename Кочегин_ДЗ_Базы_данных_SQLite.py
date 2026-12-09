import sqlite3

con = sqlite3.connect("books.db")
cur = con.cursor()

#создание таблицы Authors

query_1 = """
    CREATE TABLE IF NOT EXISTS Authors(
        id BIGINT PRIMARY KEY,
        First_Name VARCHAR(50),
        Last_Name VARCHAR(50),
        Birth_Year INT,
        Death_Year INT,
        Bio TEXT
    );
"""

#создание таблицы Books

query_2 = """
    CREATE TABLE IF NOT EXISTS Books(
        id BIGINT PRIMARY KEY,
        Title VARCHAR(255),
        Published_Date INT,
        Author_id BIGINT,
        FOREIGN KEY (Author_id) REFERENCES Authors(id)
    );
"""

cur.execute(query_1)
cur.execute(query_2)

#данные об авторах

authors = [
    (1, "Stanislaw", "Lem", 1921, 2006, "Polish science fiction writer, known for exploring artificial intelligence, space and human consciousness."),
    (2, "Ursula", "Le Guin", 1929, 2018, "American author known for her science fiction and fantasy novels."),
    (3, "Jorge Luis", "Borges", 1899, 1986, "Argentinian writer and poet, famous for philosophical fiction, mystical stories and literary paradoxes."),
    (4, "Douglas", "Adams", 1952, 2001, "British writer and humorist, best known for The Hitchhiker's Guide to the Galaxy."),
    (5, "Terry", "Pratchett", 1948, 2015, "British fantasy writer, famous for his humorous Discworld series.")
]

#данные о книгах

books = [
    (1, "Solaris", 1961, 1),
    (2, "The Cyberiad", 1965, 1),
    (3, "A Wizard of Earthsea", 1968, 2),
    (4, "The Left Hand of Darkness", 1969, 2),
    (5, "Ficciones", 1944, 3),
    (6, "The Aleph", 1949, 3),
    (7, "The Hitchhiker's Guide to the Galaxy", 1979, 4),
    (8, "The Restaurant at the End of the Universe", 1980, 4),
    (9, "The Colour of Magic", 1983, 5),
    (10, "Mort", 1987, 5)
]

#добавление данных в таблицы

cur.executemany(
    "INSERT OR IGNORE INTO Authors VALUES(?, ?, ?, ?, ?, ?);",
    authors
)

cur.executemany(
    "INSERT OR IGNORE INTO Books VALUES(?, ?, ?, ?);",
    books
)

con.commit()

#функция отображения книг

def show_books():
    results_books = cur.execute("""
        SELECT * FROM Books;
    """)

    for result in results_books:
        print(result)

#функция отображения авторов

def show_authors():
    results_authors = cur.execute("""
        SELECT * FROM Authors;
    """)

    for result in results_authors:
        print(result)

#функция добавления книги

def add_book():
    id = int(input("Enter book ID: "))
    title = input("Enter book title: ")
    published_date = int(input("Enter publication year: "))
    author_id = int(input("Enter author ID: "))

    cur.execute("""
        INSERT INTO Books VALUES (?, ?, ?, ?);
    """, (id, title, published_date, author_id))

    con.commit()

    print("Book successfully added!")

#функция добавления автора

def add_author():
    id = int(input("Enter author ID: "))
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    birth_year = int(input("Enter birth year: "))

    death_year = input("Enter death year (leave empty if alive): ")

    if death_year == "":
        death_year = None
    else:
        death_year = int(death_year)

    bio = input("Enter author biography: ")

    cur.execute("""
        INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?);
    """, (id, first_name, last_name, birth_year, death_year, bio))

    con.commit()

    print("Author successfully added!")

print("Program menu:")
print("1) Show authors")
print("2) Show books")
print("3) Add a new author")
print("4) Add a new book")

choice = input("Enter a number (1-4): ")

if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Invalid value entered")

con.close()