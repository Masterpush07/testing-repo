from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Secure API"}

# We will add the user_controller import LATER in the PR 
# to show how a new file can break company rules!