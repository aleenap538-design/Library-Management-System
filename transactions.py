from datetime import date, timedelta
from database import connect_db

LOAN_DAYS = 14        # days a member can keep a book
FINE_PER_DAY = 2.0    # fine for each late day


def issue_book(book_id, member_id):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute("SELECT title, available_copies FROM books WHERE book_id = %s", (book_id,))
        book = cur.fetchone()
        if not book:
            print("Book not found.")
            return

        cur.execute("SELECT name FROM members WHERE member_id = %s", (member_id,))
        member = cur.fetchone()
        if not member:
            print("Member not found.")
            return

        if book[1] < 1:
            print("No copies available right now.")
            return

        cur.execute(
            "SELECT txn_id FROM transactions "
            "WHERE book_id = %s AND member_id = %s AND return_date IS NULL",
            (book_id, member_id),
        )
        if cur.fetchone():
            print("This member already has this book.")
            return

        today = date.today()
        due = today + timedelta(days=LOAN_DAYS)
        cur.execute(
            "INSERT INTO transactions (book_id, member_id, issue_date, due_date) "
            "VALUES (%s, %s, %s, %s)",
            (book_id, member_id, today, due),
        )
        cur.execute(
            "UPDATE books SET available_copies = available_copies - 1 WHERE book_id = %s",
            (book_id,),
        )
        con.commit()
        print(f"'{book[0]}' issued to {member[0]}. Due date: {due}")
    except Exception as e:
        con.rollback()
        print("Error:", e)
    finally:
        cur.close()
        con.close()


def return_book(txn_id):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute(
            "SELECT book_id, due_date FROM transactions "
            "WHERE txn_id = %s AND return_date IS NULL",
            (txn_id,),
        )
        txn = cur.fetchone()
        if not txn:
            print("No active issue found with this transaction ID.")
            return

        today = date.today()
        late_days = max(0, (today - txn[1]).days)
        fine = late_days * FINE_PER_DAY

        cur.execute(
            "UPDATE transactions SET return_date = %s, fine = %s WHERE txn_id = %s",
            (today, fine, txn_id),
        )
        cur.execute(
            "UPDATE books SET available_copies = available_copies + 1 WHERE book_id = %s",
            (txn[0],),
        )
        con.commit()
        print("Book returned successfully.")
        if fine > 0:
            print(f"Late by {late_days} day(s). Fine: {fine:.2f}")
    except Exception as e:
        con.rollback()
        print("Error:", e)
    finally:
        cur.close()
        con.close()


def view_issued():
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    cur.execute(
        "SELECT t.txn_id, b.title, m.name, t.issue_date, t.due_date "
        "FROM transactions t "
        "JOIN books b ON b.book_id = t.book_id "
        "JOIN members m ON m.member_id = t.member_id "
        "WHERE t.return_date IS NULL ORDER BY t.due_date"
    )
    rows = cur.fetchall()
    if not rows:
        print("No books are currently issued.")
    else:
        print(f"\n{'TxnID':<7}{'Book':<28}{'Member':<20}{'Issued':<13}{'Due'}")
        print("-" * 80)
        for r in rows:
            print(f"{r[0]:<7}{r[1]:<28}{r[2]:<20}{str(r[3]):<13}{r[4]}")
    cur.close()
    con.close()


def view_overdue():
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    cur.execute(
        "SELECT t.txn_id, b.title, m.name, t.due_date, DATEDIFF(CURDATE(), t.due_date) "
        "FROM transactions t "
        "JOIN books b ON b.book_id = t.book_id "
        "JOIN members m ON m.member_id = t.member_id "
        "WHERE t.return_date IS NULL AND t.due_date < CURDATE()"
    )
    rows = cur.fetchall()
    if not rows:
        print("No overdue books.")
    else:
        print(f"\n{'TxnID':<7}{'Book':<28}{'Member':<20}{'Due':<13}{'Days late'}")
        print("-" * 80)
        for r in rows:
            print(f"{r[0]:<7}{r[1]:<28}{r[2]:<20}{str(r[3]):<13}{r[4]}")
    cur.close()
    con.close()