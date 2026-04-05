import sqlite3
import streamlit as st

# ---------------- DATABASE CONNECTION ----------------
conn = sqlite3.connect("crud.db", check_same_thread=False)
cursor = conn.cursor()

# ---------------- CREATE TABLE ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")
conn.commit()

# ---------------- MAIN APP ----------------
def main():
    st.title("CRUD Operations with SQLite")

    menu = ["Create", "Read", "Update", "Delete"]
    choice = st.sidebar.selectbox("Select an Operation", menu)

    # ---------------- CREATE ----------------
    if choice == "Create":
        st.subheader("Add New Record")

        name = st.text_input("Enter Name")
        email = st.text_input("Enter Email")

        if st.button("Add"):
            if name and email:
                cursor.execute(
                    "INSERT INTO users (name, email) VALUES (?, ?)",
                    (name, email)
                )
                conn.commit()
                st.success("Record Added Successfully")
            else:
                st.warning("Please enter all fields")

    # ---------------- READ ----------------
    elif choice == "Read":
        st.subheader("View Records")

        cursor.execute("SELECT * FROM users")
        data = cursor.fetchall()

        if data:
            st.dataframe(data)   # better UI than st.write
        else:
            st.info("No records found")

    # ---------------- UPDATE ----------------
    elif choice == "Update":
        st.subheader("Update Record")

        id = st.number_input("Enter ID", min_value=1, step=1)
        name = st.text_input("Enter New Name")
        email = st.text_input("Enter New Email")

        if st.button("Update"):
            cursor.execute(
                "UPDATE users SET name=?, email=? WHERE id=?",
                (name, email, id)
            )
            conn.commit()

            if cursor.rowcount:
                st.success("Record Updated Successfully")
            else:
                st.warning("Record not found")

    # ---------------- DELETE ----------------
    elif choice == "Delete":
        st.subheader("Delete Record")

        id = st.number_input("Enter ID to Delete", min_value=1, step=1)

        if st.button("Delete"):
            cursor.execute("DELETE FROM users WHERE id=?", (id,))
            conn.commit()

            if cursor.rowcount:
                st.success("Record Deleted Successfully")
            else:
                st.warning("Record not found")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    main()