from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

from app.operations import add, subtract, multiply, divide

app = FastAPI()


class CalculationInput(BaseModel):
    a: float
    b: float


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
      <body>
        <h1>Hello World</h1>
        <input id="a" type="number" />
        <input id="b" type="number" />
        <button onclick="run('add')">Add</button>
        <button onclick="run('subtract')">Subtract</button>
        <button onclick="run('multiply')">Multiply</button>
        <button onclick="run('divide')">Divide</button>
        <div id="result"></div>
        <script>
          async function run(operation) {
            const a = Number(document.getElementById('a').value);
            const b = Number(document.getElementById('b').value);
            try {
              const response = await fetch('/' + operation, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({a, b})
              });
              const data = await response.json();
              if (!response.ok) throw new Error(data.error || data.detail);
              document.getElementById('result').textContent =
                'Result: ' + data.result;
            } catch (error) {
              document.getElementById('result').textContent =
                'Error: ' + error.message;
            }
          }
        </script>
      </body>
    </html>
    """


@app.post("/add")
def add_api(values: CalculationInput):
    return {"result": add(values.a, values.b)}


@app.post("/subtract")
def subtract_api(values: CalculationInput):
    return {"result": subtract(values.a, values.b)}


@app.post("/multiply")
def multiply_api(values: CalculationInput):
    return {"result": multiply(values.a, values.b)}


@app.post("/divide")
def divide_api(values: CalculationInput):
    try:
        return {"result": divide(values.a, values.b)}
    except ValueError as exc:
        return JSONResponse(status_code=400, content={"error": str(exc)})
