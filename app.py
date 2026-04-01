import streamlit as st
import sqlite3
import pandas as pd

# 1. Database Setup: This creates a file called 'ecosolve.db' automatically
conn = sqlite3.connect('ecosolve.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS job_logs 
             (id INTEGER PRIMARY KEY, date TEXT, task TEXT, status TEXT)''')
conn.commit()

# 2. The User Interface (UI)
st.title("Eco Solve Maintenance")

menu = ["Log Task", "View Records"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Log Task":
    st.subheader("Add New Job Entry")
    date = st.date_input("Date")
    task = st.text_area("Task Description")
    status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])
    
    if st.button("Save to System"):
        c.execute("INSERT INTO job_logs (date, task, status) VALUES (?,?,?)", 
                  (date, task, status))
        conn.commit()
        st.success("Data saved successfully!")

elif choice == "View Records":
    st.subheader("Job History")
    df = pd.read_sql_query("SELECT * FROM job_logs", conn)
    st.dataframe(df) # This displays your data like an Excel sheet