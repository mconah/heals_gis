import streamlit as st
import pandas as pd

def rag_query(df: pd.DataFrame, query: str) -> str:
    """
    A simple RAG-based query system that performs keyword matching on the dataframe.
    """
    query = query.lower()
    keywords = query.split()

    # Filter the dataframe based on keywords
    results = df[df.apply(lambda row: any(keyword in str(cell).lower() for keyword in keywords for cell in row), axis=1)]

    if not results.empty:
        # Format the results into a string
        response = "Here are some results I found:\n\n"
        for _, row in results.head().iterrows():
            response += f"- {row.to_string()}\n"
    else:
        response = "I couldn't find any relevant information in the data."

    return response

def chat_interface(df: pd.DataFrame):
    st.header("Chat with your data")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about your data"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            with st.spinner("Thinking..."):
                response = rag_query(df, prompt)
                message_placeholder.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
