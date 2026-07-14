from fastapi import FastAPI, HTTPException

tasks = [{
        "id":1,
        "title": "Solve 5 DSA Questions",
        "done": True
    },
    {
       "id":2,
        "title": "Buy Clothes",
        "done": False 
    },
    {
       "id":3,
        "title": "Drink 2 Litres Water",
        "done": True
    }]

app = FastAPI()


@app.get("/")
async def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/tasks")
async def get_list():
    return [task for task in tasks]

@app.get("/tasks/{id}")
async def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {id} not found"
    )
    
         