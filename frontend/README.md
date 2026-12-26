# AutoCare — Frontend

The user interface for AutoCare: the **owner mobile app** and the **dealership desktop portal**.

## Current prototype
`autocare-react.html` — a single-file React prototype (React + Babel via CDN).
Just open it in any browser — no installation, no build step.

It shows the full flow: login (with validation), vehicle details, home dashboard,
health index, safety alerts, AI diagnosis, assistant chat, recommendations, community,
booking, history, plus the dealer portal (dashboard, vehicle, log service, fleet).
A dark/light theme toggle is included.

## Next step
Move from this single file to a proper React project (Vite), split into components,
and connect to the backend API.
