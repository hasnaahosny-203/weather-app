# Weather App

A short Python program that calls the OpenWeatherMap REST API, parses the JSON response, stores the result in a small class, and prints a formatted weather summary.

## Project structure

- `weather.py`: main script (user input and output)
- `api.py`: calls the API and reads the API key from `.env`
- `models.py`: the `WeatherReport` class (parsing, summary, save to JSON)
- `requirements.txt`: Python dependencies

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Mac/Linux
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api) and create a `.env` file in the project folder:

   ```
   OPENWEATHER_API_KEY=your_key_here
   ```

## Run

```bash
python weather.py
```

Enter a city name (for example `Cairo`) and the weather summary will be printed. The result is also saved to `last_report.json`.