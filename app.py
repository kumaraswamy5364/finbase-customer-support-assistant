
import streamlit as st
from backend.rag_pipeline import ask_question

st.set_page_config(
    page_title="FinBase Customer Support",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 FinBase Customer Support")
st.write(
    "Welcome to FinBase! Ask me anything about banking, "
    "payments, loans, credit cards, fixed deposits, or KYC."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.write(
                        f'{source["file"]} — Page {source["page"]}'
                    )

# Accept a new question
question = st.chat_input("Type your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("FinBase is searching for an answer..."):
            try:
                result = ask_question(question)
                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                if sources:
                    with st.expander("View sources"):
                        for source in sources:
                            st.write(
                                f'{source["file"]} — Page {source["page"]}'
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
