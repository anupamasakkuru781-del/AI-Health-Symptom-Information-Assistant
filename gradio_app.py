"""
gradio_app.py

Frontend for the AI RAG Chatbot.
"""

import os
import gradio as gr

from rag_pipeline import (
    build_pipeline,
    ask_pdf,
    search_document
)


# ----------------------------------------------------
# Upload Document
# ----------------------------------------------------
def upload_pdf(files, progress=gr.Progress()):

    if not files:
        return (
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "❌ Please upload a document."
        )

    try:

        info = build_pipeline(
            [file.name for file in files],
            progress
        )

        file_size = round(
            sum(
                os.path.getsize(file.name)
                for file in files
            ) / (1024 * 1024),
            2
        )

        file_names = ", ".join(
            os.path.basename(file.name)
            for file in files
        )

        return (
            file_names,
            "Multiple",
            f"{file_size} MB",
            str(info["pages"]),
            str(info["chunks"]),
            str(info["embeddings"]),
            f"{info['processing_time']} sec",
            "✅ Document processed successfully!"
        )

    except Exception as e:

        return (
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            f"❌ {str(e)}"
        )


# ----------------------------------------------------
# Ask Question
# ----------------------------------------------------
def answer_question(question, history):

    if history is None:
        history = []

    if not question.strip():
        return history, ""

    response = ask_pdf(question)

    history.append(
        {
            "role": "user",
            "content": question
        }
    )

    history.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    return history, ""

# ----------------------------------------------------
# Clear Chat
# ----------------------------------------------------
def clear_chat():
    return [],""


#-----------------------------------------------------
# Download chat history as a text file
#-----------------------------------------------------

def download_chat(history):

    if not history:
        with open("chat_history.txt", "w", encoding="utf-8") as f:
            f.write("No conversation available.")

        return "chat_history.txt"

    with open("chat_history.txt", "w", encoding="utf-8") as f:

        for message in history:

            role = message["role"].capitalize()

            f.write(f"{role}:\n")

            f.write(f"{message['content']}\n\n")

    return "chat_history.txt"

# ----------------------------------------------------
# UI
# ----------------------------------------------------
with gr.Blocks(
    title="📄 AI RAG Chatbot",
    theme=gr.themes.Soft()
) as demo:

    gr.Markdown(
    """
# 📄 AI RAG Chatbot

### Retrieval-Augmented Generation using Google Gemini & FAISS

Ask intelligent questions from your uploaded documents using semantic search and AI-powered responses.

### ✅ Supported Document Types

- 📄 PDF
- 📝 DOCX
- 📃 TXT
- 📚 Multiple Documents
"""
)
    with gr.Row():

        # ---------------- LEFT PANEL ---------------- #

        with gr.Column(scale=1):

            gr.Markdown(
"""
### 🤖 AI Models

**Embedding Model**

all-MiniLM-L6-v2

**Language Model**

Google Gemini Flash
"""
)
            documents = gr.File(
                label="📂 Upload Documents",
                file_count="multiple",
                file_types=[
                    ".pdf",     
                    ".docx",
                    ".txt"
                ]
            )
            upload_btn = gr.Button(
                "📥 Process Document",
                variant="primary"
            )

            gr.Markdown("---")

            gr.Markdown("## 📊 Document Information")

            filename = gr.Textbox(
                label="Filename",
                interactive=False
            )

            file_type = gr.Textbox(
                label="Document Type",
                interactive=False   
            )

            file_size = gr.Textbox(
                label="File Size",
                interactive=False
            )

            pages = gr.Textbox(
                label="Pages",
                interactive=False
            )

            chunks = gr.Textbox(
                label="Chunks",
                interactive=False
            )

            embeddings = gr.Textbox(
                label="Embeddings",
                interactive=False
            )

            processing_time = gr.Textbox(
                label="Processing Time",
                interactive=False
            )

            status = gr.Textbox(
                label="Status",
                interactive=False
            )

            download_file = gr.File(
            label="Download Conversation"
     )

        # ---------------- RIGHT PANEL ---------------- #

        with gr.Column(scale=2):

            gr.Markdown("## 💬 Chat")
            chatbot = gr.Chatbot(
                height=500,
                type='messages',
                show_copy_button=True,
                show_share_button=False
)
            
            gr.Markdown("## 🔍 Search Document")

            search_box = gr.Textbox(
                label="Search Keyword",
                placeholder="Enter a keyword..."
            )

            search_btn = gr.Button("Search")
            clear_search_btn = gr.Button(
    "🗑 Clear Search"
)

            search_results = gr.Textbox(
                label="Results",
                lines=8,
                interactive=False
            )

            question = gr.Textbox(
                placeholder="Ask anything about the uploaded document..."
            )

            with gr.Row():

                ask_btn = gr.Button(
                    "🚀 Ask",
                    variant="primary"
                )

                clear_btn = gr.Button(
                    "🗑 Clear Chat"
                )

                download_btn = gr.Button(
                    "⬇ Download Chat"
)

    gr.Markdown("---")

    gr.Markdown(
"""
---

## 🚀 Technologies Used

- Python
- Hugging Face Sentence Transformers
- FAISS Vector Database
- Google Gemini Flash
- Gradio

**AI RAG Chatbot**
"""
)

    # ---------------- Upload ---------------- #

    upload_btn.click(
        fn=upload_pdf,
        inputs=documents,
        outputs=[
            filename,
            file_type,
            file_size,
            pages,
            chunks,
            embeddings,
            processing_time,
            status
        ]
    )

    # ---------------- Ask ---------------- #

    question.submit(
        fn=answer_question,
        inputs=[
            question,
            chatbot
        ],
        outputs=[
            chatbot,
            question
        ]
    )

    ask_btn.click(
    fn=answer_question,
    inputs=[
        question,
        chatbot
    ],
    outputs=[
        chatbot,
        question
    ]
)

    # ---------------- Clear ---------------- #

    clear_btn.click(
        fn=clear_chat,
        outputs=[
            chatbot,
            question
        ]
    )

    # ---------------- Download ---------------- #

    download_btn.click(
    fn=download_chat,
    inputs=chatbot,
    outputs=download_file
)


    search_btn.click(
        fn=search_document,
        inputs=search_box,
        outputs=search_results
    )

    clear_search_btn.click(
        fn=lambda: ("", ""),
        outputs=[
            search_box,
            search_results
        ]
    )

demo.launch()