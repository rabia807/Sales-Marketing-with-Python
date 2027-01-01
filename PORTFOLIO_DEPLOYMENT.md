# Publish the portfolio website

The portfolio is a Streamlit app stored at `portfolio_website/app.py`. Its source is on GitHub. A public hosted URL is created only after a hosting provider connects to this repository and completes the first deployment.

## Option A — Render (configured in this repository)

A root-level `render.yaml` Blueprint is included. It configures:

- A public Python web service named `rabia-statistics-data-portfolio`
- Free compute plan
- Python 3.11.11
- Dependency installation from the repository-root `requirements.txt`
- Streamlit startup from `portfolio_website/app.py`
- The Render-assigned `$PORT` and public network binding
- Streamlit's `/_stcore/health` health endpoint
- Automatic deploys when the connected `main` branch changes

To publish:

1. Sign in to Render and connect your GitHub account if it is not connected already.
2. In Render, create a new **Blueprint** and select this repository.
3. Render reads the root `render.yaml`; review the service settings and select **Apply**.
4. Render creates and deploys the service. Open the public `onrender.com` URL shown in the service dashboard when the first deploy succeeds.
5. Check the homepage, all four project links, LinkedIn and Fiverr links on desktop and mobile.

Render free web services spin down after 15 minutes without inbound traffic. They start again when visited, which can take around a minute. The free filesystem is ephemeral, so this portfolio should not store user uploads or persistent data locally.

## Option B — Streamlit Community Cloud

1. Sign in to Streamlit Community Cloud using the GitHub account that can access this public repository.
2. Choose **Create app**.
3. Select repository `Sales-Marketing-with-Python`, branch `main`, and main file path `portfolio_website/app.py`.
4. Deploy the app and wait for Streamlit to build it.
5. Open the generated public app URL and test every project, LinkedIn, GitHub, and Fiverr link.

## Dependencies and checks

The repository-root `requirements.txt` includes Streamlit and the app's Python dependencies. GitHub Actions checks Python source syntax and runs the sales analytics and customer churn unit tests.

## Before sharing the URL

- Check the app on desktop and mobile.
- Open each project link to confirm it points to the correct repository or subfolder.
- Confirm the displayed profile details and contact links are current.
- Do not add private credentials or tokens to the repository.
- Keep project data clearly labelled as synthetic where applicable.

The app source is here: [portfolio_website/app.py](https://github.com/rabia807/Sales-Marketing-with-Python/blob/main/portfolio_website/app.py).
