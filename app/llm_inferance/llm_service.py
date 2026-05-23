import os
from pathlib import Path

from langchain_community.chat_models import ChatLlamaCpp

MODEL_FILENAME = "Phi-3.5-mini-instruct-Q4_K_M.gguf"


def find_model_path(filename: str) -> Path:
    current = Path(__file__).resolve().parent
    for parent in current.parents:
        candidate = parent / filename
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        f"Could not find model file {filename!r}. Looked in parent directories of {current}."
    )

model_path_env = os.environ.get("LLM_MODEL_PATH")
if model_path_env:
    model_path = Path(model_path_env)
    if not model_path.exists():
        raise FileNotFoundError(
            f"LLM_MODEL_PATH is set to {model_path!r}, but that file does not exist."
        )
else:
    model_path = find_model_path(MODEL_FILENAME)

llm = ChatLlamaCpp(
    model_path=str(model_path),
    n_ctx=4000,
    n_gpu_layers=0,
    verbose=False,
    max_tokens=1000,
)