import base64

# Encode your local credentials.json
with open("credentials.json", "rb") as f:
    encoded_credentials = base64.b64encode(f.read()).decode("utf-8")

# Encode your token.json
with open("token.json", "rb") as f:
    encoded_token = base64.b64encode(f.read()).decode("utf-8")

print("CREDENTIALS_BASE64 =", encoded_credentials)
print("TOKEN_BASE64 =", encoded_token)
