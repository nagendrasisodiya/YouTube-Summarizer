from langchain_classic.chains.llm import LLMChain
from youtube_transcription_and_processing import *
from prompt_templates import *
from initial_setup_for_llm import *

def summary_chain(llm, prompt, verbose=True):
    return LLMChain(llm=llm, prompt=prompt, verbose=verbose)

# retrieval function
# def genrate_answer(question, faiss_index, qa_chain, k=7):
#     relevant_context = retrieve(faiss_index, question, k)
#     # Join the document contents into a single string
#     context_text = "\n".join([doc.page_content for doc in relevant_context])
#     answer = qa_chain.predict(context=context_text, question=question)
#     return answer

def genrate_answer(question, faiss_index, qa_chain, k=4):
    relevant_context = retrieve(faiss_index, question, k)
    context_text = "\n".join([doc.page_content for doc in relevant_context])
    raw_answer = qa_chain.predict(context=context_text, question=question)

    # Extract only the first answer, ignore any generated follow-up Q&As
    clean_answer = raw_answer.strip()

    # Cut off at the first "Question:" that appears after the answer
    if "Question:" in clean_answer:
        clean_answer = clean_answer.split("Question:")[0].strip()

    # Remove any leading "Answer:" label if present
    if clean_answer.lower().startswith("answer:"):
        clean_answer = clean_answer[7:].strip()

    return clean_answer



processed_transcript=""
def summarize_video(video_url):
    # fetching transcript and processing
    global fetched_transcript, processed_transcript
    if video_url:
        fetched_transcript=get_transcript(video_url)
        processed_transcript=process(fetched_transcript)
    else:
        return "invalid url"

    if processed_transcript:
        # fetching credentials
        model_id, credential, client, project_id=setup_credential()
        params=define_parameter()

        # initializing model
        llm=initialize_model(model_id, credential, params)

        # generating prompt
        summary_prompt=create_summary_prompt()

        # creating llm chain
        chain = summary_chain(llm, summary_prompt)
        return chain.predict(transcript=processed_transcript)
    else:
        return "No transcript available for this video"



def answer_question(video_url, user_question):
    # fetching transcript and processing
    global fetched_transcript, processed_transcript
    if not processed_transcript:
        if video_url:
            fetched_transcript=get_transcript(video_url)
            processed_transcript=process(fetched_transcript)
        else:
            return " provide a valid url"

    if processed_transcript and user_question:
        # chunking transcript
        chunks=chunk_transcript(processed_transcript)

        # fetching credentials
        model_id, credential, client, project_id = setup_credential()
        params = define_parameter()

        # initializing model
        llm = initialize_model(model_id, credential, params)

        # initializing embedding function and creating indexing
        embedding_model=setup_embedding_model(credential, project_id)
        faiss_index=create_faiss_index(chunks, embedding_model)

        qa_prompt=create_qa_prompt_template()
        qa_chain=summary_chain(llm, qa_prompt)
        answer=genrate_answer(user_question, faiss_index, qa_chain)
        return answer
    else:
        return "Please provide a valid question and ensure the transcript has been fetched."
