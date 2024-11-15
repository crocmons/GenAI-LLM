from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

completion = client.chat.completions.create(
    model= "meta/llama3-70b-instruct",
    messages=[
        {"role": "user", "content": "Provide me a Data Analytics Roadmap in bullet points with step by step process."}
    ],
    temperature=0.5,
    top_p=1,
    max_tokens=1024,
    stream=True
)

for chunk in completion:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="")