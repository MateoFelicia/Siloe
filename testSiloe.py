from google import genai

client = genai.Client(
    api_key="AQ.Ab8RN6IocNmqu4_zBcsJY1hTUpEyjzf48-hMRdtKXQUBFetTYQ"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explica qué es Python en una frase."
)

print(response.text)