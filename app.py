import streamlit as st
import pandas as pd
from mistralai import Mistral

# Set page configuration
st.set_page_config(
    page_title="HBDB Banking Bot",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Mistral client
api_key = "1JzL4mI8huCfsZs69XG8xSQeauyL4M6L"
client = Mistral(api_key=api_key)

# Load FAQs
@st.cache_resource
def load_faqs():
    csv_path = "hbdb_banking_faqs (2) (1).csv"
    df = pd.read_csv(csv_path)
    return df

# Create context from FAQs
@st.cache_data
def create_context(df):
    context = "You are a helpful HBDB Banking Assistant. Here are the banking FAQs:\n\n"
    for idx, row in df.iterrows():
        context += f"Q: {row['Question']}\nA: {row['Answer']}\n\n"
    return context

# Get response from Mistral
def get_bot_response(user_query, faq_context):
    system_message = faq_context + "\nBased on the FAQs above, answer the user's banking question. If the question is not covered in the FAQs, provide helpful general banking advice and suggest contacting HBDB customer service."
    
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_query}
    ]
    
    response = client.chat.complete(
        model="mistral-large-latest",
        messages=messages,
        max_tokens=1024
    )
    
    return response.choices[0].message.content

# Load data
faq_df = load_faqs()
faq_context = create_context(faq_df)

# Title and description
st.title("🏦 HBDB Banking Assistant Bot")
st.markdown("Welcome to the HBDB Banking Bot! Ask any questions about HBDB banking services.")

# Sidebar with FAQs
with st.sidebar:
    st.header("📋 Available FAQs")
    st.markdown("**Quick Questions:**")
    for idx, row in faq_df.head(10).iterrows():
        st.write(f"• {row['Question']}")
    
    if len(faq_df) > 10:
        with st.expander("See all FAQs"):
            for idx, row in faq_df.iterrows():
                st.write(f"• {row['Question']}")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me about HBDB banking services..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    with st.chat_message("assistant"):
        response = get_bot_response(prompt, faq_context)
        st.markdown(response)
    
    # Add bot response to history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p style='color: gray; font-size: 12px;'>HBDB Banking Assistant | Powered by Mistral AI</p>
</div>
""", unsafe_allow_html=True)
