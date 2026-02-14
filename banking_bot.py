import pandas as pd
import os
from mistralai import Mistral

# Initialize Mistral client
api_key = "1JzL4mI8huCfsZs69XG8xSQeauyL4M6L"
client = Mistral(api_key=api_key)

# Load the banking FAQs from CSV
def load_faqs():
    csv_path = "hbdb_banking_faqs (2) (1).csv"
    df = pd.read_csv(csv_path)
    return df

# Format FAQs as context for the model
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

# Main function for testing
if __name__ == "__main__":
    df = load_faqs()
    context = create_context(df)
    
    # Test query
    test_query = "How do I open a savings account?"
    response = get_bot_response(test_query, context)
    print(f"User: {test_query}")
    print(f"Bot: {response}")
