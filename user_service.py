def update_user_profile(user_id, email_address):
    # GitHub thinks this is perfect. But it's a security leak!
    print(f"DEBUG: Updating profile for user {user_id} with email {email_address}")
    return {"status": "updated"}
