import psycopg2
from sentence_transformers import SentenceTransformer

# Load the same model your main app uses
model = SentenceTransformer('all-MiniLM-L6-v2')

# Replace these with your actual Supabase Database URL (found in Project Settings > Database)
DATABASE_URL="postgresql://postgres.gtiarlnzskjketvrkjnn:rootdbpgvector@aws-1-ap-southeast-2.pooler.supabase.com:5432/postgres"

def get_embedding(text: str):
    return model.encode(text).tolist()

def store_rule(content: str):
    """Saves the Company Rule into Supabase memory."""
    embedding = get_embedding(content)
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO code_embeddings (repo_name, file_path, content, embedding) VALUES (%s, %s, %s, %s)",
            ("testing-repo", "COMPANY_STANDARDS.md", content, embedding)
        )
        conn.commit()
        print("✅ Rule successfully memorized by AI!")
    finally:
        cur.close()
        conn.close()

def search_rules(new_code: str):
    """Checks new code against the memorized rules."""
    query_vector = str(get_embedding(new_code))
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    try:
        # This is the "Semantic Search" part
        query = """
            SELECT content, 1 - (embedding <=> %s::vector) as similarity
            FROM code_embeddings
            WHERE 1 - (embedding <=> %s::vector) > 0.4
            ORDER BY similarity DESC LIMIT 1;
        """
        cur.execute(query, (query_vector, query_vector))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()