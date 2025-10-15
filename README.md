# Workout Planner

A smart assistant for planning and tracking your run workouts using OpenAI, Google Calendar, and weather data.

## Features

- **Natural Language Agent:** Ask questions about your planned runs and activities.
- **Google Calendar Integration:** Fetches personal and run events from your Google Calendars.
- **Weather Forecast:** Retrieves weather forecasts for Montreal to help decide between indoor and outdoor runs.
- **OpenAI & LangChain Agents:** Choose between OpenAI function calling or LangChain agent for your queries.

## Project Structure

```
.
├── main.py
├── agents/
│   ├── workout_scheduler_langchain.py
│   └── workout_scheduler_openai.py
├── tools/
│   ├── google_calendar.py
│   └── weather.py
├── .env
├── my-project-gmap-252012-287dc58895ec.json
├── pyproject.toml
└── README.md
```

## Setup

1. **Clone the repository**

2. **Install dependencies**

    Install uv if you don't have it. Then install the dependencies
   ```sh
   uv sync
   ```

3. **Environment Variables**

   Create a `.env` file in the root directory with the following content:

   ```
   OPENAI_API_KEY=your_openai_api_key
   ```

4. **Google Calendar API**

   - Place your Google service account JSON file (e.g., `my-project-gmap-252012-287dc58895ec.json`) in the project root.
   - Share your Google Calendars with the service account email found in the JSON file.

5. **Configure Calendar IDs**

   - Personal calendar: hardcoded as `ninigobeil@gmail.com` in [`get_personal_activities`](tools/google_calendar.py).
   - Run calendar: hardcoded as `5fc0a803832a36812d4e6c3c1efe340efea37a37c6a0db14b8eef5840b6b862c@group.calendar.google.com` in [`get_run_activities`](tools/google_calendar.py).

## Usage

Run the main script:

```sh
python main.py
```

This will prompt both the LangChain and OpenAI agents with a sample question about your runs and the weather.

## Customization

- To change the calendars or location for weather, edit the relevant functions in [`tools/google_calendar.py`](tools/google_calendar.py) and [`tools/weather.py`](tools/weather.py).
- To add more tools or agent logic, see [`agents/workout_scheduler_openai.py`](agents/workout_scheduler_openai.py) and [`agents/workout_scheduler_langchain.py`](agents/workout_scheduler_langchain.py).

## License

MIT License

---

**Note:** This project is for educational and personal use. Protect your API keys and credentials.