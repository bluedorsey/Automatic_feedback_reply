from langchain_core.runnables import RunnableBranch, RunnableLambda
from app.chains.generator import positive_chain, negative_chain


def sentiment_value(payload):
    if isinstance(payload, dict):
        return str(payload.get('sentiment', '')).lower()
    return str(getattr(payload, 'sentiment', '')).lower()

contiditional_chain = RunnableBranch(
    (lambda x: sentiment_value(x) == 'positive', positive_chain),
    (lambda x: sentiment_value(x) == 'negative', negative_chain),
    positive_chain
)