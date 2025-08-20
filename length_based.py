from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

import os
base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path,'Building Machine Learning Systems with Python - Second Edition.pdf' )

loader = PyPDFLoader(file_path)
docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap = 0,
    separator=''
)

result = splitter.split_documents(docs)

print(len(result))
print(result[1].page_content)
print(result[1].metadata)