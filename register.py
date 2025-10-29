import streamlit as st

if "users" not in  st.session_state:
    st.session_state.users=[]

form_one=st.form("Register form",clear_on_submit=True)
with form_one:
    username=st.text_input("Enter username:")
    password=st.text_input("Enter password:")
    form1_submit=form_one.form_submit_button("Register")        
if form1_submit:
    b={"user":username,
       "pass":password
       }
    if st.session_state.users:
        exi=False
        for i in st.session_state.users:
            if i["user"]==b["user"]:
                exi=True
                break
        if exi:
             st.write("username alredy exists")   
        else: 
            st.session_state.users.append(b) 
            st.write("successfully registered!!")
    else:
        st.session_state.users.append(b)
        st.write("Successfully registered!!")
st.write("Registered Users:",st.session_state.users)
    