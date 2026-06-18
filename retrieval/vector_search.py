"""Vector candidate retrieval over the Neo4j 5.x native vector index."""

from __future__ import annotations

from sentence_transformers import SentenceTransformer

from .embed import embed_text


def vector_candidates(
    driver,
    embedder: SentenceTransformer,
    query: str,
    k: int = 10,
) -> list[dict]:
    """Return the top-k vector-similar recipes for a natural-language query."""

    qvec = embed_text(embedder, query)

    cypher = """
    CALL db.index.vector.queryNodes('recipe_descriptions', $k, $vector)
    YIELD node, score
    RETURN node.id AS recipe_id, node.name AS name, score
    ORDER BY score DESC
    """

    with driver.session() as session:
        rows = session.run(cypher, k=k, vector=qvec)
        return [
            {
                "recipe_id": row["recipe_id"],
                "name": row["name"],
                "score": float(row["score"]),
            }
            for row in rows
        ]