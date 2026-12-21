import mysql.connector
from database import connect_db


def add_book(title, author, isbn, copies):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute(
            "INSERT INTO books (title, author, isbn, total_copies, available_copies) "
            "VALUES (%s, %s, %s, %s, %s)",
            (title, author, isbn, copies, copies),
        )
        con.commit()
        print("Book added successfully.")
    except mysql.connector.Error as e:
        print("Error:", e)
    finally:
        cur.close()
        con.close()


def view_books():
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    cur.execute("SELECT book_id, title, author, isbn, available_copies FROM books")
    rows = cur.fetchall()
    if not rows:
        print("No books found.")
    else:
        print(f"\n{'ID':<5}{'Title':<30}{'Author':<22}{'ISBN':<16}{'Available'}")
        print("-" * 80)
        for r in rows:
            print(f"{r[0]:<5}{r[1]:<30}{r[2]:<22}{r[3]:<16}{r[4]}")
    cur.close()
    con.close()


def search_book(keyword):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    like = f"%{keyword}%"
    cur.execute(
        "SELECT book_id, title, author, isbn, available_copies FROM books "
        "WHERE title LIKE %s OR author LIKE %s OR isbn LIKE %s",
        (like, like, like),
    )
    rows = cur.fetchall()
    if not rows:
        print("No matching books.")
    for r in rows:
        print(f"ID: {r[0]} | {r[1]} | {r[2]} | ISBN: {r[3]} | Available: {r[4]}")
    cur.close()
    con.close()


def delete_book(book_id):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
        con.commit()
        print("Book deleted." if cur.rowcount else "Book not found.")
    except mysql.connector.Error as e:
        print("Cannot delete this book:", e)
    finally:
        cur.close()
        con.close()