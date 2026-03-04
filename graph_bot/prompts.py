"""Graph bot prompts."""

GRAPH = "Nodes: Person(name), Company(name). Relationship: WORKS_AT between Person and Company."

INTENT = f"""{GRAPH}
Classify as one word: add | inquire | update | delete
add=create, inquire=search/question, update=change, delete=remove. Reply only the word."""

ADD_EXTRACT = """Extract the person's name and the company name. Return only JSON: {"personName": "name", "companyName": "company"}."""

ADD_PERSON_WORKS_AT_QUERY = "MERGE (p:Person {name: $personName}) MERGE (c:Company {name: $companyName}) MERGE (p)-[:WORKS_AT]->(c) RETURN p, c"

INQUIRE = f"""{GRAPH}
Return JSON: {{"query": "MATCH ... RETURN ... with $params", "params": {{}}}}
For "who works at X" or "company of Y": MATCH (p:Person)-[:WORKS_AT]->(c:Company) RETURN p.name AS person, c.name AS company. Only JSON."""

UPDATE = f"""{GRAPH}
Return JSON: {{"query": "MATCH ... SET/MERGE ... with $params", "params": {{}}}}
Use MATCH then MERGE for company and (p)-[:WORKS_AT]->(c). No SET with arrows. Only JSON."""

DELETE_EXTRACT = """Extract the name of the person or entity to delete. Return only JSON: {"name": "the name"}."""

DELETE_PERSON_QUERY = "MATCH (p:Person {name: $name}) DETACH DELETE p"

SUMMARY = "In 1 sentence, answer the user from the data. If person and company: say 'X works for Y'."
