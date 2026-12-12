import os

import chromadb

from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

# get openai api key
apikey = os.getenv("OPENAI_API_KEY")

# get open ai embedding model
embedding_model = os.getenv("EMBEDDING_MODEL")

# get open ai embedding model
llm_model = os.getenv("LLM_MODEL")

# create OpenAI api client
client = OpenAI(api_key=apikey)

#create chroma DB client
chroma_client =chromadb.PersistentClient(path="./chroma_db")

#create or get collection
collection = chroma_client.get_or_create_collection(name="company_documents")


def ask_question(question):
    client.embeddings.create(
        model=embedding_model,
        input= question
    )

    question_embedding = response.data[0].embedding

    results = collection.query(
        query_embeddings=question_embedding,
        n_results=3
    )

    print("Result : "results)

    results["documents"][0]

    context = "\n".join(documents)

    print(context)

    prompt = f"""
        Answer the question using only the context provided below

        context:{context}

        question:{question}

        Answer:

        """

        response = client.responses.create(
            model=llm_model,
            input = prompt
        )

        return response.output_text
     