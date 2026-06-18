"""Hybrid GraphRAG retrieval."""

from __future__ import annotations

from sentence_transformers import SentenceTransformer

from .vector_search import vector_candidates
from .traversal import expand_context
from .fuse import fuse


def hybrid_retrieve(
    driver,
    embedder: SentenceTransformer,
    query: str,
    k: int = 10,
) -> list[dict]:
    """Run the full hybrid pipeline for a single natural-language query."""

    vector_results = vector_candidates(
        driver=driver,
        embedder=embedder,
        query=query,
        k=k,
    )

    contexts = {}

    for item in vector_results:
        recipe_id = item["recipe_id"]
        contexts[recipe_id] = expand_context(driver, recipe_id)

    fused_results = fuse(vector_results, contexts)

    return fused_results[:k]