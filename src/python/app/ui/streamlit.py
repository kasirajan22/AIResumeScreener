import streamlit as st
import requests

st.title("Resume Screener")

uploaded_file = st.file_uploader("Upload your resume (PDF format)", type=["pdf"])

if uploaded_file is not None:
    st.write("File uploaded successfully!", uploaded_file.name)
    print("Uploaded file:", uploaded_file.name)
    if(st.button("Process Resume")):    
        # Call the FastAPI endpoint to process the uploaded file
        response = requests.post("http://localhost:8000/screening/", files={"resume": uploaded_file})
        if response.status_code == 200:
            st.success("Resume processed successfully!")
            st.json(response.json())
            response_data = response.json()

            st.write("Candidate Status : ", response_data.get("candidate_status"))
        else:
            st.error("Error processing resume.")