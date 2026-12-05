from fastapi import FastAPI, Body, HTTPException, status, Path
from uuid import uuid4
from fastapi.responses import JSONResponse
from Schemas import CostCreateSchema, CostResponseSchema, CostUpdateSchema




app = FastAPI()


costs = {}

@app.post("/costs", status_code=status.HTTP_201_CREATED, response_model=CostResponseSchema)
def create_cost(cost : CostCreateSchema):
    cost_id = str(uuid4())
    costs[cost_id] = cost
    cost_data = cost.model_dump()
    return {**cost_data, 'cost_id': cost_id}


@app.get("/costs", status_code=status.HTTP_200_OK, response_model=list[CostResponseSchema])
def get_costs(): 
    return [{**cost.model_dump(), "cost_id": cost_id} for cost_id, cost in costs.items()]



@app.get("/costs/{cost_id}", response_model=CostResponseSchema, status_code=status.HTTP_200_OK)
def retriever(cost_id: str):
    if cost_id not in costs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Cost not found')
    return {**costs[cost_id].model_dump(), 'cost_id': cost_id}


@app.put("/costs/{cost_id}", response_model=CostResponseSchema)
def editor(cost: CostUpdateSchema, cost_id: str):
    if cost_id not in costs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='cost id not found')
    costs[cost_id] = cost
    return {**costs[cost_id].model_dump(), 'cost_id': cost_id}
    



@app.delete('/costs/{cost_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id: str):
    if cost_id not in costs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='cost id not found')
    del costs[cost_id]
