from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from app.llm_inferance.llm_service import llm
from app.schema.schema import Sentiment

parser=JsonOutputParser(pydantic_object=Sentiment)

Sentiment_analysis=PromptTemplate(
    template="""You are a sentiment classification assistant.

Classify the overall sentiment of the feedback.

Rules:
- If the feedback is mostly praise with small minor complaints, classify as 'positive'
- If the feedback mainly expresses dissatisfaction, frustration, anger, defects, or disappointment, classify as 'negative'
- Focus on the OVERALL tone, not isolated words

Feedback:
{feedback}

{formated_instruction}""",
    input_variables=['feedback'],
    partial_variables={'formated_instruction': parser.get_format_instructions()}
)


sentiment_chain = Sentiment_analysis | llm.bind(temperature = 0.7) | parser