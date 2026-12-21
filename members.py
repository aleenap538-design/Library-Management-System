from datetime import date
import mysql.connector
from database import connect_db


def add_member(name, email, phone):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute(
            "INSERT INTO members (name, email, phone, joined_date) VALUES (%s, %s, %s, %s)",
            (name, email, phone, date.today()),
        )
        con.commit()
        print("Member added successfully.")
    except mysql.connector.Error as e:
        print("Error:", e)
    finally:
        cur.close()
        con.close()


def view_members():
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    cur.execute("SELECT member_id, name, email, phone, joined_date FROM members")
    rows = cur.fetchall()
    if not rows:
        print("No members found.")
    else:
        print(f"\n{'ID':<5}{'Name':<22}{'Email':<28}{'Phone':<15}{'Joined'}")
        print("-" * 80)
        for r in rows:
            print(f"{r[0]:<5}{r[1]:<22}{r[2]:<28}{str(r[3]):<15}{r[4]}")
    cur.close()
    con.close()


def delete_member(member_id):
    con = connect_db()
    if con is None:
        return
    cur = con.cursor()
    try:
        cur.execute("DELETE FROM members WHERE member_id = %s", (member_id,))
        con.commit()
        print("Member deleted." if cur.rowcount else "Member not found.")
    except mysql.connector.Error as e:
        print("Cannot delete this member:", e)
    finally:
        cur.close()
        con.close()