from app.config import settings
print("API key loaded:", bool(settings.groq_api_key))
print("Database URL loaded:", bool(settings.database_url))
