from sentence_transformers import SentenceTransformer, util

# Load the model once at startup (this is a lightweight, fast model)
model = SentenceTransformer("all-MiniLM-L6-v2")


def compute_semantic_match(resume_text: str, jd_text: str) -> dict:
    """
    Computes similarity using sentence embeddings instead of raw word overlap.
    This is 'Method B' - catches conceptual matches TF-IDF misses,
    e.g. 'built REST APIs' matching 'backend development experience'.
    """
    embeddings = model.encode([resume_text, jd_text], convert_to_tensor=True)

    similarity = util.cos_sim(embeddings[0], embeddings[1]).item()
    match_percentage = round(similarity * 100, 2)

    return {
        "method": "Semantic Embedding (Sentence-BERT)",
        "match_score_percent": match_percentage
    }