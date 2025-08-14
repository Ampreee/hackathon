import streamlit as st
import requests

st.set_page_config(page_title="URL Answer Fetcher", page_icon="🔗")

st.title("🔗 URL Answer Fetcher")

# Input from user
user_url = st.text_input("Paste the URL here:")

# Endpoint where you send the URL
API_ENDPOINT = "http://localhost:8000/get-answer"  # Change this to your actual API

if st.button("Get Answer"):
    if user_url.strip():
        try:
            with st.spinner("Fetching answer..."):
                response = requests.post(API_ENDPOINT, json={"url": user_url})
                response.raise_for_status()
                data = response.json()
                
                # Assuming API returns {"answer": "..."}
                answer = data.get("answer", "No 'answer' field in response.")
                st.success("Answer fetched successfully!")
                st.write(answer)

        except requests.exceptions.RequestException as e:
            st.error(f"Error fetching data: {e}")
        except ValueError:
            st.error("Invalid JSON response from API.")
    else:
        st.warning("Please paste a URL first.")
