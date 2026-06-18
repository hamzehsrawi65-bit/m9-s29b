"""Score fusion: combine vector similarity with a structural signal."""

from __future__ import annotations


STRUCTURAL_BOOST_PER_FIELD = 0.1


def _has_value(value) -> bool:
    if value is None:
        return False

    if isinstance(value, list):
        return len(value) > 0

    return True


def fuse(
    vector_results: list[dict],
    contexts: dict[str, dict],
) -> list[dict]:
    """Combine vector similarity with structural completeness into one ranking."""

    fused = []

    for result in vector_results:
        recipe_id = result["recipe_id"]
        context = contexts.get(
            recipe_id,
            {
                "cuisine": None,
                "author": None,
                "ingredients": [],
            },
        )

        boost = 0.0

        if _has_value(context.get("cuisine")):
            boost += STRUCTURAL_BOOST_PER_FIELD

        if _has_value(context.get("author")):
            boost += STRUCTURAL_BOOST_PER_FIELD

        if _has_value(context.get("ingredients")):
            boost += STRUCTURAL_BOOST_PER_FIELD

        final_score = float(result["score"]) + boost

        fused.append(
            {
                "recipe_id": recipe_id,
                "name": result["name"],
                "score": final_score,
                "context": context,
            }
        )

    fused.sort(key=lambda item: item["score"], reverse=True)

    return fused