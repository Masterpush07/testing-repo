# Engineering & Security Standards
1. **Financials:** All monetary transactions must be processed in integers (cents).
2. **Logging (CRITICAL):** Never log Personally Identifiable Information (PII) like emails, passwords, or phone numbers in plain text. You MUST use the `mask_pii()` function from `utils.py` before logging any user data.