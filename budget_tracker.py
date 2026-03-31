import streamlit as st
import pandas as pd
from datetime import datetime

if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'Expense Item', 'Amount Spent (RM)'])

st.title("Personal Budget Tracker")

st.header("Add a New Expense")

with st.form("expense_form"):

    date = st.date_input("Date", datetime.now())
    
    expense_item = st.text_input("Expense Item")
    
    amount = st.text_input("Amount Spent (RM)")
    

    submitted = st.form_submit_button("Add Expense")
    
    if submitted:
        try:
            # Check if expense item is empty
            if not expense_item:
                st.error("Please enter an expense item!")
            else:
                # Convert amount to float and validate
                amount_float = float(amount)
                
                # Check if amount is negative
                if amount_float < 0:
                    st.error("Amount cannot be negative! Please enter a positive number.")
                else:
                    # Add expense to session state
                    new_expense = pd.DataFrame({
                        'Date': [date],
                        'Expense Item': [expense_item],
                        'Amount Spent (RM)': [amount_float]
                    })
                    
                    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)
                    st.success(f"Expense '{expense_item}' added successfully!")
                    
        except ValueError:
            st.error("Invalid amount! Please enter a valid number.")

st.header("Expense Summary")

if not st.session_state.expenses.empty:
    # Format the date column to show in the same format as your image
    display_df = st.session_state.expenses.copy()
    display_df['Date'] = pd.to_datetime(display_df['Date']).dt.strftime('%Y-%m-%d')
    display_df['Amount Spent (RM)'] = display_df['Amount Spent (RM)'].apply(lambda x: f"{x:.2f}")
    
    st.table(display_df)
    
    total_expenses = st.session_state.expenses['Amount Spent (RM)'].sum()
    st.write(f"**Total Expenses: RM {total_expenses:.2f}**")
else:
    st.info("No expenses added yet. Add your first expense above!")