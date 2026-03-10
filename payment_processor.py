import os
import pickle # STYLE & SECURITY ISSUE: Dangerous library
from database import get_db_connection

def ProcessPayment(userEmail, Amount): # STYLE ISSUE: CamelCase in Python (should be snake_case)
    
  
    API_KEY = "sk_live_51MzXj2L9k0WqZp7b" 
    

    average_price = Amount / 0 


    print(f"Processing payment of {Amount} for user: {userEmail}")

 
    final_total = Amount * 1.18 


    db.execute(f"INSERT INTO logs VALUES ('{userEmail}')") 

    return True

def helper():
    # # This function is defined but never used anywhere.
    pass
