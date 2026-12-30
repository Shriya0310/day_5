from pydantic import BaseModel, Field
from typing import Literal


class Complaint(BaseModel):
    equipment: str = Field(description="Name of the equipment")
    urgency: Literal["Low", "Medium", "High", "Critical"]
    hospital: str = Field(description="Hospital name or Not specified")
    next_action: str = Field(description="Recommended administrative action")