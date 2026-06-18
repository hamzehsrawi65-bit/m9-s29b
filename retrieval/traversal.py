"""Structural context expansion via 1-hop Cypher traversal."""

from __future__ import annotations


def expand_context(driver, recipe_id: str) -> dict:
    """Return the 1-hop structural context for a :Recipe node."""

    cypher = """
    MATCH (r:Recipe {id: $id})
    OPTIONAL MATCH (r)-[:OF_CUISINE]->(c:Cuisine)
    OPTIONAL MATCH (r)-[:BY_AUTHOR]->(a:Author)
    OPTIONAL MATCH (r)-[:USES_INGREDIENT]->(i:Ingredient)
    RETURN c.name AS cuisine,
           a.name AS author,
           collect(DISTINCT i.name) AS ingredients
    """

    with driver.session() as session:
        row = session.run(cypher, id=recipe_id).single()

    if row is None:
        return {
            "cuisine": None,
            "author": None,
            "ingredients": [],
        }

    ingredients = [
        item for item in row["ingredients"]
        if item is not None
    ]

    return {
        "cuisine": row["cuisine"],
        "author": row["author"],
        "ingredients": sorted(ingredients),
    }