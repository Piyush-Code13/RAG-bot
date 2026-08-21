# import streamlit as st
# st.title("Hello World")
# st.header("My first Streamlit app")
# name =  st.text_input("Enter your Name")
# st.write(name)
# # st.button("Instagram")
# if st.button("Instagram"):
#     st.write("Instagram cliked")
# age=st.number_input("Enter your age")
# age=st.slider("Enter your age",1,100)
# course=st.selectbox("Choose your courses",["C++","Python","SQL","Java"])
# agree=st.checkbox("I agree")

# gender =st.radio("Gender",
#                  ["Male", "Female"])
# question=st.text_area("Ask a question")
# upload=st.file_uploader("Upload your resume",type=("pdf"))
# st.sidebar.title("Menu")
# st.sidebar.selectbox("",["Personal Information", "Course Details","Resume"])

# col1,col2=st.columns(2)
# with col1:
#     st.header("Input")
# with col2:
#     st.header("Ouput")
# prompt = st.chat_input("Ask something...")
# if prompt:
#     with st.chat_message("Assistant"):
#         st.write("this is an assistance ")
# import ollama 
# question=input("Ask your question")
# response = ollama.chat(
#     model="llama3.2",
#     messages=[
#         {
#             "role":"user",
#             "content":question
#         }
#     ]
# )
# answer=response["message"]["content"]
# print(answer)
# import ollama
# import streamlit as st
# # st.title("Chat with ollama")
# question = st.chat_input("Ask me something: ")
# if question:
#     with st.chat_message("user"):
#         st.write(question)
#     response = ollama.chat(
#         model="llama3.2",
#         messages=[
#             {
#                 "role":"user",
#                 "content":question
#             }
#         ]
#     )
#     answer=response["messages"]["content"]
#     with st.chat_message("assistant"):
#         st.write(answer)
# import streamlit as st
# import ollama

# # -----------------------------
# # Page Configuration
# # -----------------------------

# st.set_page_config(
#     page_title="RAG Bot",
#     page_icon="🤖"
# )

# st.title("🤖 RAG BOT")
# st.write("Ask questions about your documents.")


# # -----------------------------
# # Load Document
# # -----------------------------

# def load_document():
#     with open("data/python.txt", "r", encoding="utf-8") as file:
#         text = file.read()

#     return text


# # -----------------------------
# # Create Chunks
# # -----------------------------

# def create_chunks(text):
#     chunks = text.split("\n\n")

#     # Remove empty chunks and extra spaces
#     chunks = [chunk.strip() for chunk in chunks if chunk.strip()]

#     return chunks


# # -----------------------------
# # Find Relevant Chunks
# # -----------------------------

# def find_relevant_chunks(question, chunks):

#     question_words = question.lower().split()

#     scored_chunks = []

#     for chunk in chunks:

#         chunk_words = chunk.lower().split()

#         score = 0

#         for word in question_words:

#             if word in chunk_words:
#                 score += 1

#         scored_chunks.append((score, chunk))

#     # Sort by score
#     scored_chunks.sort(reverse=True)

#     # Take top 3 chunks
#     relevant_chunks = []

#     for score, chunk in scored_chunks[:3]:

#         if score > 0:
#             relevant_chunks.append(chunk)

#     return relevant_chunks


# # -----------------------------
# # Ask Ollama
# # -----------------------------

# def ask_ollama(question, context):

#     prompt = f"""
# You are a helpful assistant.

# Answer the user's question using ONLY the information provided
# in the context below.

# If the answer is not available in the context, say:
# "I don't know based on the provided documents."

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     response = ollama.chat(
#         model="llama3.2",
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     )

#     return response["message"]["content"]


# # -----------------------------
# # Load and Process Document
# # -----------------------------

# try:
import streamlit as st
import ollama

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="RAG Bot",
    page_icon="🤖"
)

st.title("🤖 RAG BOT")
st.write("Ask questions about your documents.")


# -----------------------------
# Load Document
# -----------------------------

def load_document():
    with open("knowledge.txt", "r", encoding="utf-8") as file:
        text = file.read()

    return text


# -----------------------------
# Create Chunks
# -----------------------------

def create_chunks(text):
    chunks = text.split("\n\n")

    # Remove empty chunks and extra spaces
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]

    return chunks


# -----------------------------
# Find Relevant Chunks
# -----------------------------

def find_relevant_chunks(question, chunks):

    question_words = question.lower().split()

    scored_chunks = []

    for chunk in chunks:

        chunk_words = chunk.lower().split()

        score = 0

        for word in question_words:

            if word in chunk_words:
                score += 1

        scored_chunks.append((score, chunk))

    # Sort by score
    scored_chunks.sort(reverse=True)

    # Take top 3 chunks
    relevant_chunks = []

    for score, chunk in scored_chunks[:3]:

        if score > 0:
            relevant_chunks.append(chunk)

    return relevant_chunks


# -----------------------------
# Ask Ollama
# -----------------------------

def ask_ollama(question, context):

    prompt = f"""
You are a helpful assistant.

Answer the user's question using ONLY the information provided
in the context below.

If the answer is not available in the context, say:
"I don't know based on the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


# -----------------------------
# Load and Process Document
# -----------------------------

try:

    document = load_document()

    chunks = create_chunks(document)

except FileNotFoundError:

    st.error("knoledge.txt file was not found inside the data folder.")

    st.stop()


# -----------------------------
# User Question
# -----------------------------

question = st.text_input(
    "Ask me something...",
    placeholder="What is Python?"
)


# -----------------------------
# Generate Answer
# -----------------------------

if question:

    with st.spinner("Thinking..."):

        relevant_chunks = find_relevant_chunks(
            question,
            chunks
        )

        if not relevant_chunks:

            st.warning(
                "I couldn't find relevant information in the document."
            )

        else:

            # Combine relevant chunks
            context = "\n\n".join(relevant_chunks)

            answer = ask_ollama(
                question,
                context
            )

            st.subheader("Answer")

            st.write(answer)

            # Show retrieved information
            with st.expander("View Retrieved Context"):

                for i, chunk in enumerate(relevant_chunks):

                    st.write(f"**Chunk {i + 1}**")

                    st.write(chunk)

                    st.divider()
                    