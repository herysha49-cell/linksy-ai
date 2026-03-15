from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from config import MODEL_NAME

def download_model():
    print("📥 Скачивание модели DeepSeek...")
    print("⏳ Это может занять 5-10 минут...")
    
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float16,
        low_cpu_mem_usage=True
    )
    
    print("✅ Модель скачана")
    return tokenizer, model

def check_model():
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        return True
    except:
        return False