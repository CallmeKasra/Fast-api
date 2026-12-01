from fastapi import FastAPI, Body, HTTPException, status, Path
from uuid import uuid4
from fastapi.responses import JSONResponse
from Schemas import PersonResponseSchema






app = FastAPI()


costs = dict()

@app.post("/costs", response_model=PersonResponseSchema)
def create_cost(description: str = Body(embed=True, min_length=1, max_length=100), amount: float = Body(embed=True, ge=0.0)):
    cost_id = str(uuid4())
    costs[cost_id] = {'description': description, 'amount': amount}
    return JSONResponse(status_code=status.HTTP_201_CREATED, content={"id": cost_id, "description": description, "amount": amount})


@app.get("/costs")
def get_costs():
    return JSONResponse(status_code=status.HTTP_200_OK, content=costs)



@app.get("/costs/{cost_id}")
def retriever(cost_id : str = Path(min_length=1)):
    if cost_id in costs:
        return JSONResponse(status_code=status.HTTP_200_OK, content={'cost_id': cost_id, 'result': costs[cost_id]})
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='the input id is not found')


@app.put("/costs/{cost_id}")
def editor(cost_id: str = Path(min_length=1), new_cost: float = Body(gt=0, embed=True)):
    if cost_id in costs:
        costs[cost_id]['amount'] = new_cost
        return JSONResponse(status_code=status.HTTP_200_OK, content=costs[cost_id])
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='the input id not found')



@app.delete('/costs/{cost_id}')
def deletor(cost_id: str = Path(min_length=1)):
    if cost_id in costs:
        del costs[cost_id]
        return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content={'result': 'the cost was deleted successfullu'})
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Item not found in costs')