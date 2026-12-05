from pydantic import BaseModel, Field, field_validator
from uuid import UUID


class BaseCostSchema(BaseModel):
    cost_name: str = Field(min_length=2)
    description: str | None = None
    amount: float = Field(gt=0)

    @field_validator('cost_name', mode='before')
    def cost_validator(cls, value):
        if isinstance(value, str):
            return value.lower().strip()
        return value

class CostCreateSchema(BaseCostSchema):
    pass

class CostResponseSchema(BaseCostSchema):
    cost_id: UUID    

class CostUpdateSchema(BaseCostSchema):
    pass
