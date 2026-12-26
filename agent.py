from google import genai

client = genai.Client()

reply = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Say hello to supergates in one short sentence.",
)
print(reply.output_text)