import os

import chromadb

from dotenv import load_dotenv
from openai import OpenAI

# load env property
load_dotenv()

# get the open ai api key
apikey = os.getenv("OPENAI_API_KEY")

# read the embedding model
embedding_model =os.getenv("EMBEDDING_MODEL")

# create openAI api client 
client = OpenAI(api_key = apikey)

# create ChromaDB client
chroma_client=chromadb.PersistentClient(path="./chroma_db")


# create or get the collection 
chroma_client.get_or_create_collection(name="company_documents")


# read the document+ 
# split into chunks + 
# generate emedding+ 
# store into  chroma collection

with open("documents/company.txt","r") as file:
    data = file.read()

    chunks =data.split("\n")

    # print(chunks)

    for index, chunks in enumerate[str](chunks):

        response =client.embeddings.create(
            model = embedding_model,
            input =chunks
        )

        print(response)

        embedding = response.data[0].embedding

        collection.add(
            ids = [f"chunk_{index}"],
            documents = [chunks],
            embedding=embedding
        )
print("Document successfully stored in chromaDB.")   

