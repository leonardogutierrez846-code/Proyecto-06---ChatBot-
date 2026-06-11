from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma

load_dotenv()

DATA_PATH = "data"
DB_PATH = "chroma_db"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def main():
    try:
        txt_loader = DirectoryLoader(
            DATA_PATH,
            glob="**/*.txt",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}
        )

        md_loader = DirectoryLoader(
            DATA_PATH,
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}
        )

        documents = txt_loader.load()
        documents.extend(md_loader.load())

        print(f"Documentos encontrados: {len(documents)}")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        chunks = splitter.split_documents(documents)

        print(f"Fragmentos generados: {len(chunks)}")

        embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
        Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=DB_PATH
        )

        print("Base vectorial creada correctamente.")

    except Exception as e:
        print("Error:")
        print(e)


if __name__ == "__main__":
    main()