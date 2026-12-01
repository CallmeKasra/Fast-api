from pydantic import BaseModel

class BaseCostSchema(BaseModel):
    name: str

class CostCreateSchema(BaseCostSchema):
    name_id = int

class CostResponseSchema(BaseCostSchema):
    pass

class CostUpdateSchema(BaseCostSchema):
    pass