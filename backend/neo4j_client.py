from neo4j import GraphDatabase
import os
import config  # Load server settings for standalone commands too.

# Neo4j connection configuration. These are read from environment variables so you
# can point the code at Neo4j Desktop (bolt://localhost:7687) or AuraDB as needed.
NEO4J_URI = os.environ.get("NEO4J_URI", "")
NEO4J_USER = os.environ["NEO4J_USER"]
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD", "")
if not all((NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)):
    raise ImportError("Neo4j sync is disabled. Configure backend/.env to enable it.")

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

def close_driver():
    driver.close()
