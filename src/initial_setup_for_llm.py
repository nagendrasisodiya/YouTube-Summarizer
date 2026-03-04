import os

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials, APIClient
from ibm_watsonx_ai.foundation_models.utils.enums import DecodingMethods
from langchain_community.vectorstores import FAISS
from langchain_ibm import WatsonxLLM, WatsonxEmbeddings
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv(dotenv_path=r"D:\WrokSpace\GEN-AI\YouTube-Summarizer\.env")

def setup_credential():
    model_id="ibm/granite-3-3-8b-instruct"
    project_id=os.getenv("WATSONX_PROJECT_ID")
    credential = Credentials(
        url='https://eu-de.ml.cloud.ibm.com',
        api_key=os.getenv("WATSONX_API_KEY")
    )
    client = APIClient(credential)
    return model_id, credential, client, project_id



def define_parameter():
    return {
        GenParams.DECODING_METHOD: DecodingMethods.GREEDY,
        GenParams.MAX_NEW_TOKENS:900,
    }


def initialize_model(model_id, credentials, parameters):
    return WatsonxLLM(
        model_id=model_id,
        url=credentials.get("url"),
        project_id=os.getenv("WATSONX_PROJECT_ID"),
        params=parameters
    )


def chunk_transcript(processed_transcript, chunk_size=200, chunk_overlap=20):
    text_splitter=RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks=text_splitter.split_text(processed_transcript)
    return chunks


def setup_embedding_model(credential, project_id):
    return WatsonxEmbeddings(
        model_id="ibm/slate-30m-english-rtrvr-v2",
        url=credential["url"],
        project_id=project_id
    )

def create_faiss_index(chunks, embedding_model):
    # creating a faiss index from text chunks using specified embedding model
    return FAISS.from_texts(chunks, embedding_model)


# Performing similarity search
def retrieve(faiss_index, query, k=3):
    results=faiss_index.similarity_search(query, k=k)
    return results

