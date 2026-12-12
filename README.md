# Singapore Transit Emergency Agent

ADK agent for Singapore MRT disruptions.
Built for a DevFest codelab.

## Files
- agent.py - ADK agent definition.
- tools.py - transit tools.

## Setup
Needs GOOGLE_API_KEY in .env (never commit).

## Run
set -a; source .env; set +a
adk run . "your question"
