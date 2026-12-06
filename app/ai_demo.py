import torch
from transformers import AutoModel
import openai

model = AutoModel.from_pretrained("acme/m", trust_remote_code=True)
weights = torch.load("w.pt")
MODEL = "gpt-4o"
