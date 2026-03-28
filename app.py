import streamlit as st
st.set_page_config(page_title="Expense Tracker",page_icon="💰")
st.title("Expense Tracker :money_with_wings:")
if 'expenses' not in st.session_state:
    st.session_state.expenses = []    
col1, col2 = st.columns(2)
with col1:
    st.subheader("Add New Expense")
    with st.form("expense_form", clear_on_submit=True):
        name = st.text_input("Expense Name")
        amount = st.number_input("Amount", min_value=0.0, format="%.2f")
        category = st.selectbox("Category", ["Food", "Transport", "Entertainment", "Utilities", "Other"])
        date = st.date_input("Date")
        submitted = st.form_submit_button("Add Expense")
        if submitted:
            st.session_state.expenses.append({
                "name": name,
                "amount": amount,
                "category": category,
                "date": date
            })
            st.success("Expense added successfully!")
with col2:
    st.subheader("Expense List")
    if st.session_state.expenses:
        for idx, expense in enumerate(st.session_state.expenses):
            st.write(f"{idx+1}. {expense['name']} - ${expense['amount']:.2f} - {expense['category']} - {expense['date']}")
    else:
        st.info("No expenses added yet.")
    total = sum(exp['amount'] for exp in st.session_state.expenses)
    st.subheader(f"Total Spent: ₹{total:.2f}")

                      
