
from embedding import search_docs


def ask_rag(model, user_input):

    # cari context dari vector db
    context = search_docs(user_input)

    # prompt rag
    prompt = f"""
Kamu adalah AI Study Assistant.

Jawab pertanyaan berdasarkan konteks materi berikut.

Jika jawaban tidak ada di konteks,
jawab dengan pengetahuan umum secara singkat.

====================
KONTEKS:
{context}
====================

PERTANYAAN:
{user_input}
"""

    response = model.generate_content(prompt)

    return response.text
