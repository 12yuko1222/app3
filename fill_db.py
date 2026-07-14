from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

#نجهز البيئة

DATA_PATH = r"data"
CHROMA_PATH = r"chroma_db"

chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

colleation = chroma_client.get_or_create_collection(name="clinical_trial_guidelines")

#تحميل الدوكيومنت  

loader = PyPDFDirectoryLoader(DATA_PATH)

raw_documents = loader.load()

#تقسيم الدوكيومنت

text_splitter = RecursiveCharacterTextSplitter(
   chunk_size=1000,
   chunk_overlap=500,
   length_function=len,
   is_separator_regex=False,
)
()
chunks = text_splitter.split_documents(raw_documents)

#التجهيز لاضافة  بكروما 

documents = []
metadata = []
ids = []

i = 0

for chunk in chunks:
    documents.append(chunk.page_content)
    ids.append("ID"+str(i))
    metadata.append(chunk.metadata)

    i += 1

#اضافة بكروما 


colleation.upsert(
    documents=documents,
    metadatas=metadata,  # تم تصحيح الكلمة هنا من metsdatas إلى metadatas
    ids=ids
)

####