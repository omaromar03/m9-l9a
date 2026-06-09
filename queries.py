NS = "http://aispire.example.org/recipes/"


def q1():
    """List all recipes and their names. Variables: ?recipe ?name. 15 rows."""
    return """
PREFIX :    <http://aispire.example.org/recipes/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name ?name .
}
ORDER BY ?name
"""


def q2():
    """Italian recipes matched via prefLabel OR altLabel. Variables: ?recipe ?name."""
    return """
PREFIX :    <http://aispire.example.org/recipes/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name    ?name ;
            :cuisine ?cuisine .

    { ?cuisine skos:prefLabel "Italian" }
    UNION
    { ?cuisine skos:altLabel  "italiano" }
}
ORDER BY ?name
"""


def q3():
    """Recipes published after 2020 with their primary ingredient URI. Variables: ?recipe ?ingredient."""
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?ingredient
WHERE {
    ?recipe a :Recipe ;
            :year              ?year ;
            :primaryIngredient ?ingredient .

    FILTER (?year > 2020)
}
ORDER BY ?recipe
"""