import mysql.connector
import streamlit as st
mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password = "reet",
    database="crud"
)
mycursor = mydb.cursor()
print("connection established")
def main():
    st.title("Crud operations with mysql")
    option = st.sidebar.selectbox("Select an operation ",("Create","Read","Update","Delete"))
    if option == "Create":
        st.subheader("Create a Record")
        name = st.text_input("Enter name")
        email = st.text_input("Enter email")
        if st.button("Create"):
            sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
            val = (name, email)
            mycursor.execute(sql, val)
            mydb.commit()
            st.success("Record created successfully")

    elif option == "Read":
        st.subheader("Read a Record")
        mycursor.execute("select * from users")
        myresult = mycursor.fetchall()
        for row in myresult:
            st.write(row)
    elif option == "Update":
        st.subheader("Update a Record")
        id= st.number_input("enter id")
        name = st.text_input("Enter name")
        email = st.text_input("Enter email")

        if st.button("Update"):
            sql = "UPDATE users SET name = %s, email = %s WHERE id = %s"
            val = (name, email, id)
            mycursor.execute(sql, val)
            mydb.commit()
            st.success("Record updated successfully")

    else:
        st.subheader("Delete a Record")
        id= st.number_input("enter id")
        if st.button("Delete"):
            sql = "DELETE FROM users WHERE id = %s"
            val = (id,)
            mycursor.execute(sql, val)
            mydb.commit()
            st.success("Record deleted successfully")



if __name__ == "__main__":
    main()