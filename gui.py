import streamlit as st
from student import StudentManagementSystem

student_instance=StudentManagementSystem()

tab1,tab2,tab3,tab4=st.tabs(["add students","view student details"])

course=["python","java","testing","robotics"]

with tab1:
    st.header("add new students")
    name=st.text_input("add students name")
    age=st.int_input("add age")
    course=st.selectbox("select the course",["python","java","testing","robotics"])
    mark=st.int_input("enter your marks")
    st.button("submit")
    st.warning("students not found....!")
    
with tab2:
    st.header("view details of students")
    if records:
        print(records)
    else:
        print("no records found...!")
    if st.status():
        st.table(records)
    else:
        st.warning("records not found....!")
        
with tab3:
    st.header("update students")
    
with tab4:
    st.header("delete students")

                   
                     
       
