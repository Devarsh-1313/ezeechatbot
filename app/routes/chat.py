from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import time

from app.models.schemas import ChatRequest
from app.services.embedding import get_embeddings
from app.services.llm import generate_stream
from app.services.stats_service import update_stats
from app.services.retrieval import retrieve_relevant_chunks, build_context

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    start_time = time.time()

    # Step 1: Generate query embedding
    query_embedding = get_embeddings([request.user_message])[0]

    # Step 2: Retrieve relevant chunks (clean abstraction)
    chunks = retrieve_relevant_chunks(
    request.bot_id,
    query_embedding,
    request.user_message   # 🔥 ADD THIS
)

    # Step 3: Handle no relevant data (hallucination control)
    if not chunks:
        update_stats(request.bot_id, tokens=0, unanswered=True, latency=0)
        return {
            "response": "I could not find this information in the provided knowledge base."
        }

    # Step 4: Build controlled context
    context = build_context(chunks)

    # Step 5: Streaming response
    def stream():
        full_response = ""

        try:
            for token in generate_stream(
                context,
                request.user_message,
                request.conversation_history
            ):
                full_response += token
                yield token

        except Exception as e:
            yield "\n[Error generating response]"

        # Step 6: Update stats
        latency = int((time.time() - start_time) * 1000)

        update_stats(
            request.bot_id,
            tokens=len(full_response),
            unanswered=False,
            latency=latency
        )

    # return StreamingResponse(stream(), media_type="text/plain")
    full_response = ""

    for token in generate_stream(context, request.user_message, request.conversation_history):
        full_response += token

    latency = int((time.time() - start_time) * 1000)
    update_stats(request.bot_id, len(full_response), False, latency)

    return {"response": full_response}

# from fastapi import APIRouter
# from fastapi.responses import StreamingResponse
# import time

# from app.models.schemas import ChatRequest
# from app.services.embedding import get_embeddings
# from app.services.llm import generate_stream
# from app.services.stats_service import update_stats
# from app.services.retrieval import retrieve_relevant_chunks, build_context

# router = APIRouter()


# @router.post("/chat")
# def chat(request: ChatRequest):

#     start_time = time.time()

#     # Step 1: Generate query embedding
#     query_embedding = get_embeddings([request.user_message])[0]

#     # Step 2: Retrieve relevant chunks (clean abstraction)
#     chunks = retrieve_relevant_chunks(request.bot_id, query_embedding)

#     # Step 3: Handle no relevant data (hallucination control)
#     if not chunks:
#         update_stats(request.bot_id, tokens=0, unanswered=True, latency=0)
#         return {
#             "response": "I could not find this information in the provided knowledge base."
#         }

#     # Step 4: Build controlled context
#     context = build_context(chunks)

#     # Step 5: Streaming response
#     def stream():
#         full_response = ""

#         try:
#             for token in generate_stream(
#                 context,
#                 request.user_message,
#                 request.conversation_history
#             ):
#                 full_response += token
#                 yield token

#         except Exception as e:
#             yield "\n[Error generating response]"

#         # Step 6: Update stats
#         latency = int((time.time() - start_time) * 1000)

#         update_stats(
#             request.bot_id,
#             tokens=len(full_response),
#             unanswered=False,
#             latency=latency
#         )

#     # return StreamingResponse(stream(), media_type="text/plain")
#     full_response = ""

#     for token in generate_stream(context, request.user_message, request.conversation_history):
#         full_response += token

#     latency = int((time.time() - start_time) * 1000)
#     update_stats(request.bot_id, len(full_response), False, latency)

#     return {"response": full_response}