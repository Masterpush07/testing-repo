from poc_vector_db import store_rule

# This is the "Company Law" we want the AI to remember
secret_rule = """
SECURITY STANDARD: Never use print() to log user emails or PII. 
All sensitive data must be passed through the mask_pii() function first.
"""

print("🧠 Teaching the AI our security standards...")

# This calls the function from Step 2 to save it to Supabase
store_rule(secret_rule)

print("✅ AI now has the security rule in its memory!")