# # import numpy as np
# # from app.services.vector_store import search_faiss

# # # You can tune this threshold
# # SIMILARITY_THRESHOLD = 0.75


# # def cosine_similarity(a, b):
# #     return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# # def retrieve_relevant_chunks(bot_id, query_embedding, k=5):
# #     """
# #     Retrieve top-k chunks and filter based on similarity threshold
# #     """

# #     results = search_faiss(bot_id, query_embedding, k)

# #     if not results:
# #         return []

# #     # If you want to improve further, store embeddings and compute similarity here
# #     return results


# # def build_context(chunks, max_tokens=1500):
# #     """
# #     Combine chunks into final context while limiting size
# #     """

# #     context = ""
# #     for chunk in chunks:
# #         if len(context) + len(chunk) > max_tokens:
# #             break
# #         context += chunk + "\n"

# #     return context.strip()

# from app.services.vector_store import search_faiss, load_all_chunks


# def keyword_search(chunks, query):
#     results = []
#     query_words = query.lower().split()

#     for chunk in chunks:
#         if any(word in chunk.lower() for word in query_words):
#             results.append(chunk)

#     return results


# def retrieve_relevant_chunks(bot_id, query_embedding, query, k=10):

#     # semantic search
#     semantic_chunks = search_faiss(bot_id, query_embedding, k)

#     # keyword fallback
#     all_chunks = load_all_chunks(bot_id)
#     keyword_chunks = keyword_search(all_chunks, query)

#     # combine
#     combined = list(set(semantic_chunks + keyword_chunks))

#     return combined[:k]

from app.services.vector_store import search_faiss, load_all_chunks


def keyword_search(chunks, query):
    results = []
    query_words = query.lower().split()

    for chunk in chunks:
        if any(word in chunk.lower() for word in query_words):
            results.append(chunk)

    return results


def retrieve_relevant_chunks(bot_id, query_embedding, query, k=10):
    # ✅ Semantic search
    semantic_chunks = search_faiss(bot_id, query_embedding, k)

    # ✅ Keyword fallback (IMPORTANT)
    try:
        all_chunks = load_all_chunks(bot_id)
        keyword_chunks = keyword_search(all_chunks, query)
    except:
        keyword_chunks = []

    # ✅ Combine both
    combined = list(set(semantic_chunks + keyword_chunks))

    return combined[:k]


# ✅ THIS IS WHAT WAS MISSING
def build_context(chunks):
    return "\n".join(chunks)