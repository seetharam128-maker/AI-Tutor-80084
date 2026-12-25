
from pathlib import Path

from transformers import GPT2Tokenizer, BertTokenizer
import sentencepiece as spm


# =====================================================
# 1. LOAD PRETRAINED TOKENIZERS ONCE
# =====================================================

bpe_tokenizer = GPT2Tokenizer.from_pretrained("gpt2")

wordpiece_tokenizer = BertTokenizer.from_pretrained(
    "bert-base-uncased"
)


# =====================================================
# 2. SENTENCEPIECE UNIGRAM CONFIGURATION
# =====================================================

BACKEND_DIR = Path(__file__).resolve().parents[2]

UNIGRAM_MODEL_PATH = (
    BACKEND_DIR / "app" / "tokenization" / "unigram.model"
)


def get_unigram_tokenizer():

    if not UNIGRAM_MODEL_PATH.exists():
        raise ValueError(
            "Unigram model is not available. "
            "Please create unigram.model before using Unigram tokenization."
        )

    return spm.SentencePieceProcessor(
        model_file=str(UNIGRAM_MODEL_PATH)
    )


# =====================================================
# 3. TOKENIZATION SERVICE
# =====================================================

def tokenize_text(text: str, algorithm: str):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    if algorithm == "word":
        tokens = text.split()

    elif algorithm == "character":
        tokens = list(text)

    elif algorithm == "bpe":
        tokens = bpe_tokenizer.tokenize(text)

    elif algorithm == "wordpiece":
        tokens = wordpiece_tokenizer.tokenize(text)

    elif algorithm == "unigram":

        unigram_tokenizer = get_unigram_tokenizer()

        tokens = unigram_tokenizer.encode(
            text,
            out_type=str
        )

    else:
        raise ValueError("Unsupported tokenization algorithm")

    return {
        "success": True,
        "original_text": text,
        "algorithm": algorithm,
        "tokens": tokens,
        "token_count": len(tokens)
    }
