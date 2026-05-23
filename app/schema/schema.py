from pydantic import BaseModel, Field
from typing import Literal, Optional

class Sentiment(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(
        description='Generate the sentiment of the given feedback'
    )
    goodthings: Optional[list[str]] = Field(
        default=None,
        description='List out the good points in the feedback'
    )
    badthings: Optional[list[str]] = Field(
        default=None,
        description='List out the bad points in the feedback'
    )

class email(BaseModel):
    subject: str = Field(description='Best suited subject for the email')
    body: str = Field(description='Reply to the feedback regarding the sentiment')

class validator(BaseModel):
    status: Literal[
        "approved",
        "needs_review",
        "rejected"
    ] = Field(description='Check if the generated email is acceptable or not?')
    confidence: float = Field(
        default=0.0,
        ge=0,
        le=1,
        description='Generate the confidence score'
    )
    issue: Optional[list[str]] = Field(
        default=None,
        description='List out the issues in the email'
    )

class ValidationResult(BaseModel):
    status: Literal[
        "approved",
        "needs_review",
        "rejected"
    ] = Field(description='Evaluation result for the generated email')
    confidence: float = Field(
        default=0.0,
        ge=0,
        le=1,
        description='Confidence score for the validation result'
    )
    issues: Optional[list[str]] = Field(
        default=None,
        description='List out the issues in the email'
    )
    