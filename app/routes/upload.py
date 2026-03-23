from fastapi import APIRouter, HTTPException
import uuid

from app.models.schemas import UploadRequest
from app.utils.fetcher import fetch_content
from app.services.chunking import chunk_text
from app.services.embedding import get_embeddings
from app.services.vector_store import save_to_faiss

router = APIRouter()


@router.post("/upload")
def upload_data(request: UploadRequest):
    try:
        # Step 1: Generate unique bot ID
        bot_id = str(uuid.uuid4())

        # Step 2: Fetch content (text or URL)
        content = fetch_content(request)

        if not content or not content.strip():
            raise HTTPException(status_code=400, detail="Empty content provided.")

        # Step 3: Chunking
        chunks = chunk_text(content)

        if not chunks or len(chunks) == 0:
            raise HTTPException(
                status_code=422,
                detail="Could not extract any usable chunks from the provided content."
            )

        # ✅ DEBUG (you can remove later)
        print("---- DEBUG UPLOAD ----")
        print("CONTENT:", content[:200])
        print("TOTAL CHUNKS:", len(chunks))
        print("----------------------")

        # Step 4: Generate embeddings
        embeddings = get_embeddings(chunks)

        if not embeddings or len(embeddings) == 0:
            raise HTTPException(
                status_code=500,
                detail="Embedding generation failed."
            )

        # Step 5: Store in FAISS
        save_to_faiss(bot_id, chunks, embeddings)

        # Step 6: Return response
        return {
            "bot_id": bot_id,
            "chunks": len(chunks),
            "message": "Knowledge base created successfully"
        }

    except HTTPException as e:
        raise e

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )