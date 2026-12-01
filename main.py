
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="My Cloud Service",
    description="Мой облачный калькулятор"
)

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Облачный калькулятор</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 500px;
                margin: 60px auto;
                padding: 20px;
                background: #f3f4f6;
            }
            .calculator {
                background: white;
                padding: 30px;
                border-radius: 12px;
            }
            input {
                box-sizing: border-box;
                width: 100%;
                padding: 12px;
                margin: 8px 0 16px;
            }
            button {
                padding: 12px 18px;
                margin: 5px;
                cursor: pointer;
            }
            #result {
                font-size: 20px;
                font-weight: bold;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
        <div class="calculator">
            <h1>Облачный калькулятор</h1>
            <p>Введите два числа:</p>

            <label>Первое число:</label>
            <input id="a" type="number" step="any" value="5">

            <label>Второе число:</label>
            <input id="b" type="number" step="any" value="10">

            <button onclick="calculate('sum')">Сложить</button>
            <button onclick="calculate('multiply')">Умножить</button>

            <div id="result">Результат появится здесь</div>
        </div>

        <script>
            async function calculate(operation) {
                const a = document.getElementById("a").value;
                const b = document.getElementById("b").value;
                const output = document.getElementById("result");

                if (a === "" || b === "") {
                    output.textContent = "Введите оба числа!";
                    return;
                }

                try {
                    const response = await fetch(
                        `/${operation}?a=${encodeURIComponent(a)}&b=${encodeURIComponent(b)}`
                    );

                    if (!response.ok) {
                        throw new Error("Ошибка запроса");
                    }

                    const data = await response.json();
                    output.textContent = "Результат: " + data.result;

                } catch (error) {
                    output.textContent = "Не удалось выполнить запрос";
                }
            }
        </script>
    </body>
    </html>
    """

@app.get("/sum")
def calculate_sum(a: float, b: float):
    return {
        "number1": a,
        "number2": b,
        "result": a + b
    }

@app.get("/multiply")
def calculate_multiply(a: float, b: float):
    return {
        "number1": a,
        "number2": b,
        "result": a * b
    }
