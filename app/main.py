from app.chains.sentiment import sentiment_chain
from app.chains.generator import positive_chain, negative_chain
from app.chains.validator import validator_chain

feedback = input('enter the feedback')
sentiment_result = sentiment_chain.invoke({'feedback': feedback})

sentiment = None
if isinstance(sentiment_result, dict):
    sentiment = sentiment_result.get('sentiment')
elif sentiment_result is not None:
    sentiment = getattr(sentiment_result, 'sentiment', None)

if isinstance(sentiment, str) and sentiment.lower() == 'positive':
    result = positive_chain.invoke({'feedback': feedback})
elif isinstance(sentiment, str) and sentiment.lower() == 'negative':
    result = negative_chain.invoke({'feedback': feedback})
else:
    result = positive_chain.invoke({'feedback': feedback})

validator = validator_chain.invoke(
    {'subject': result.subject, 'body': result.body}
)

if validator.status:
    print("\nEMAIL APPROVED\n")

    print("Subject:")
    print(result.subject)

    print("\nBody:")
    print(result.body)
else:
    print("\nEMAIL REJECTED\n")

    print(validator.issues)