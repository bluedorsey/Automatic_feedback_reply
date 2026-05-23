from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from app.schema.schema import ValidationResult
from app.llm_inferance.llm_service import llm

parser = PydanticOutputParser(
    pydantic_object=ValidationResult
)

validator_prompt = PromptTemplate(
    template="""
Validate this email.

Subject:
{subject}

Body:
{body}

{format_instruction}
""",
    input_variables=["subject", "body"],
    partial_variables={
        "format_instruction":
        parser.get_format_instructions()
    }
)

validator_chain = (
    validator_prompt| llm.bind(temperature=0)| parser
)