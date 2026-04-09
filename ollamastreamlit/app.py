import streamlit as st
from ollama import Client

# ✅ Fixed the host string (removed "&quo;")
client = Client(host="http://localhost:11434")

st.set_page_config(
    page_title="Custom LLM model by Prakash Senapati - Ollama",
    layout="centered"
)

st.title("Mr. Aftab Khan - Ollama App")

prompt = st.text_area("Enter your prompt:", height=200)

if st.button("Generate Response"):
    # ✅ Fixed logic: Check if prompt is empty, not if it matches the model name
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Thinking..."):
            try:
                response = client.chat(
                    model="deepseek-r1:1.5b",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                
                st.success("Response Generated!")
                # ✅ Accessing the response object correctly
                st.write(response.message.content)
            except Exception as e:
                st.error(f"Error: {e}. Make sure Ollama is running.")