# Havi_J 🌦️

**A desktop weather application built with Python and PySide6.**

Havi_J is a desktop weather dashboard that combines real-time weather information, a five-day forecast, visual weather backgrounds, and basic weather analysis in a single interface.

The project focuses on presenting weather data through an interactive and visually engaging desktop experience.

## Features

- **Current Weather:** Displays current weather conditions, temperature, humidity, wind speed, and atmospheric pressure.
- **5-Day Forecast:** Provides a multi-day weather forecast.
- **Dynamic Weather Visuals:** Displays weather-related video backgrounds based on current conditions.
- **Weather History:** Stores weather data locally in CSV format.
- **Weather Analysis:** Includes a rule-based analysis component that generates basic insights and recommendations.
- **Desktop Interface:** Built with PySide6, featuring a dark-themed dashboard.
- **Background Data Fetching:** Uses a separate worker thread to retrieve weather information without blocking the interface.

## Technology Stack

- Python
- PySide6
- OpenWeather API
- Qt Multimedia
- Pandas
- Requests

## Project Structure

```text
Havi_J/
│
├── ai/
│   └── analyzer.py
│
├── api/
│   └── weather_api.py
│
├── assets/
│   ├── icons/
│   └── videos/
│
├── data/
│   ├── history.py
│   └── weather_history.csv
│
├── ui/
│   ├── ai_card.py
│   ├── card.py
│   ├── error_dialog.py
│   ├── forecast_card.py
│   ├── main_window.py
│   ├── video_card.py
│   └── weather_card.py
│
├── utils/
│   └── weather_worker.py
│
├── config.py
├── main.py
├── requirements.txt
└── weather_chart.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/BigLopBad/Havi_J.git
cd Havi_J
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

The application requires an API key from [OpenWeather](https://openweathermap.org/api).

Create a `.env` file in the project root:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Keep your API key private. Do not commit the `.env` file to the repository.

### 5. Run the application

```bash
python main.py
```

## AI & Future Development

The project includes an initial weather analysis component.

Currently, the analysis is based on predefined rules and weather conditions rather than a trained machine learning model.

The AI section is still under development and is intended to be expanded in future iterations.

## Project Status

**Under Development**

The core weather dashboard and data retrieval components are implemented. Further improvements to the analysis system, application architecture, and user experience are planned.

## License

No license has been specified yet. Please contact the repository owner before redistributing or reusing this project.