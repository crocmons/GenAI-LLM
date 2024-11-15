from langchain_huggingface import HuggingFaceEndpoint

from dotenv import load_dotenv
load_dotenv()

import os

HUGGINGFACEHUB_API_TOKEN = os.getenv("HF_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-7b",
    task="text-generation",
    max_new_tokens=100,
    do_sample=False
)

llm.invoke("""<|begin_of_text|><|start_header_id|>user<|end_header_id|>Machine learning<|eot_id|><|start_header_id|>assistant<|end_header_id|>""")