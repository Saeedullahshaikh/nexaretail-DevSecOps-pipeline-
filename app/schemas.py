"""Request and response schemas."""

from pydantic import BaseModel, ConfigDict, Field


class ValidationRequest(BaseModel):
    """Small example payload used to demonstrate input validation."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    customer_id: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    quantity: int = Field(ge=1, le=1000)


class ValidationResponse(BaseModel):
    """Validated response returned by the demonstration endpoint."""

    accepted: bool
    customer_id: str
    quantity: int
