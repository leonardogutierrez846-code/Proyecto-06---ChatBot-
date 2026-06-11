from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

DB_PATH = "chroma_db"
K_RESULTS = 3


def generar_respuesta(question, docs):
    if not docs:
        return "No encontré información suficiente en los documentos."

    context = "\n\n".join([doc.page_content for doc in docs])

    palabras_clave = question.lower().replace("¿", "").replace("?", "").split()

    coincidencias = 0
    for palabra in palabras_clave:
        if len(palabra) > 3 and palabra in context.lower():
            coincidencias += 1

    if coincidencias == 0:
        return "No encontré información suficiente en los documentos."

    return context


def main():
    try:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        db = Chroma(
            persist_directory=DB_PATH,
            embedding_function=embeddings
        )

        retriever = db.as_retriever(search_kwargs={"k": K_RESULTS})

        print("Sistema RAG iniciado en modo local.")
        print("Escribe tu pregunta o escribe 'salir' para terminar.\n")

        while True:
            question = input("Pregunta: ")

            if question.lower() == "salir":
                print("Programa finalizado.")
                break

            docs = retriever.invoke(question)
            respuesta = generar_respuesta(question, docs)

            print("\nRespuesta:")
            print(respuesta)

            print("\nFragmentos fuente usados:")
            for i, doc in enumerate(docs, start=1):
                source = doc.metadata.get("source", "Fuente desconocida")
                print(f"\nFuente {i}: {source}")
                print(doc.page_content[:300])

            print("\n" + "-" * 60 + "\n")

    except Exception as e:
        print("Ocurrió un error en la aplicación:")
        print(e)


if __name__ == "__main__":
    main()