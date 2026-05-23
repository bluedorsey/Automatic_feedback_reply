from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from app.schema.schema import email
from app.llm_inferance.llm_service import llm

parser=PydanticOutputParser(pydantic_object=email)

positive = PromptTemplate(
    template="""
Write positive customer support email.

Feedback:
{feedback}

{format_instruction}
""",
    input_variables=['feedback'],
    partial_variables={"format_instruction":
        parser.get_format_instructions()}
)


negative = PromptTemplate(
    template="""
Write apology email.

Feedback:
{feedback}

{format_instruction}
""",
    input_variables=['feedback'],
    partial_variables={"format_instruction":
        parser.get_format_instructions()}

)


positive_chain = positive | llm.bind(temperature=0.7) | parser
negative_chain = negative | llm.bind(temperature=0.7) | parser