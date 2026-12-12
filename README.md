# Singapore Transit Emergency Agent

A Singapore transit emergency rerouting agent built with Google ADK during the Virtual DevFest MENA 2026 codelab. When MRT service is disrupted, it checks what is happening and recommends practical alternative routes so commuters can keep moving.

## Features

- **Live incidents** — checks current MRT disruptions, delays, and affected stations.
- **MRT schedule** — looks up train schedules and service status for a line or station.
- **Alternative routes** — suggests bus, bridging-bus, and rail-detour options with estimated duration and fare.

## How it works

- `agent.py` defines the ADK `root_agent` (`emergency_responder`) powered by Gemini, with instructions to assess the disruption first, then propose ranked alternatives.
- `tools.py` provides the agent's tool functions for transit status, schedules, and alternative-route planning, which the agent calls before answering.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install google-adk
```

Create a `.env` file with your own Gemini API key:

```
GOOGLE_API_KEY=your-key-here
GOOGLE_GENAI_USE_ENTERPRISE=false
```

> Never commit `.env` — it is listed in `.gitignore`.

## Run

```bash
set -a; source .env; set +a
adk run . "I am stranded at Jurong East MRT trying to reach Buona Vista. What should I do?"
```

## Example output

For a major East-West Line delay between Jurong East and Buona Vista, the agent recommends heading to Jurong East Bus Interchange and taking **bus 105 or 197** to Buona Vista (~26 minutes, fastest option), with the free SMRT bridging bus and a North-South + Circle Line rail detour as alternatives.

## Tech stack

- Python
- Google Agent Development Kit (ADK)
- Gemini
- Singapore MRT / bus transit data tools
