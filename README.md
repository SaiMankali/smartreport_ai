<<<<<<< HEAD
# SmartReport AI 2.0 - Docker + n8n + Ollama

Local proof of concept. Uses **real local LLM inference**, not simulated AI. Sample transactions are fictional.

## Requirements
- Docker Desktop with Compose, enough free disk space for model downloads.
- Ideally 16 GB RAM; smaller laptops may be slow. CPU inference supported.
- Internet connection for the first Docker image and model downloads.

## Quick start
1. Extract this folder and open a terminal inside `smartreport_ai`.
2. `docker compose up -d --build`
3. `docker compose exec ollama ollama pull llama3.2:3b`
4. Open http://localhost:5678 and create your local n8n owner account.
5. In n8n, import `n8n/smartreport_workflow.json` (menu: Import from File).
6. Save and **publish/activate** the workflow. Check that its production webhook path is `smartreport`.
7. Open http://localhost:8501, upload `sample_sales.csv`, click **Generate AI Business Report**.
8. Inspect executions in n8n if the dashboard reports an error.

### How it works
Streamlit -> n8n Webhook -> FastAPI/Pandas metrics -> Ollama LLM (HTTP Request node) -> n8n combines response -> Streamlit dashboard.

### Troubleshooting
- `404 webhook not registered`: publish/activate workflow; test webhooks require 'Listen for test event' and a different URL.
- `model not found`: run the Ollama pull command above.
- Timeout: local model may be slow; retry or choose a smaller Ollama model and update the n8n HTTP node's model field.
- Docker Desktop not running: start it before `docker compose up`.
- HTTP node issues: inspect the n8n execution and confirm `jsonBody` expressions evaluate to JSON objects; node behavior may change with n8n versions.

### Scope and safety
- **Prototype only**, no authentication or customer isolation on dashboard/webhook. Ports are localhost-bound; do not expose publicly.
- Use fictional or explicitly authorized data. Do not publish customer data in demos.
- Calculations assume no partial payments, returns, taxes or discounts; not accounting-grade.
- AI insights may be inaccurate; human review is required.
- To distribute to clients, add authentication, validation, observability, data retention rules, TLS, backups and audit logging.
- n8n is orchestrating AI calls, while Python performs deterministic calculations.

## Commands
- `docker compose ps`
- `docker compose logs -f dashboard n8n analytics ollama`
- `docker compose down` (retains persistent n8n/model volumes)

## Demo plan
Record a 45-60 second screen capture: CSV upload -> click -> KPI cards -> AI summary -> n8n workflow canvas. Share the recording, not a public local URL.

## Documentation
- https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/
- https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/
- https://docs.ollama.com/api/generate
=======
🤖 Introducing SmartReport AI | Automate Your Business Reporting with AI!

🚀 Still spending hours preparing daily Excel reports? Let AI do the work for you!

Introducing SmartReport AI, an AI-powered business reporting automation solution designed to help small businesses, distributors, retailers, and growing businesses simplify their daily reporting processes.

💡 What Can SmartReport AI Do?

✅ Automate daily sales and business reports
✅ Reduce repetitive manual Excel work
✅ Transform raw business data into meaningful insights
✅ Generate automated summaries and reports
✅ Identify business trends and performance metrics
✅ Help business owners make faster, data-driven decisions
✅ Save valuable time and improve operational efficiency

🛠️ Technology Stack:

🐳 Docker: Containerized environment for running automation services.
🔄 n8n: Automates and orchestrates the reporting workflow.
🧠 Ollama: Runs local Large Language Models (LLMs) to generate AI-powered business insights.
🐍 Python: Handles data cleaning, processing, and KPI calculations.
📊 Excel/CSV: Provides daily sales and transaction data.
📧 Email Integration: Automates report delivery to business owners.

How It Works:

📥 Business Data → ⚙️ Automated Processing → 📊 KPI Calculations → 🧠 Ollama AI Insights → 📧 Automated Reports

🎯 Who Can Benefit?

🏪 Retail Stores & Small Businesses
📦 Distributors & Wholesalers
📊 Sales & Operations Teams
🏢 Growing Businesses
💼 Business Owners & Entrepreneurs

🌟 Why SmartReport AI?

Less Manual Work. More Insights. Smarter Decisions.
Focus on growing your business while SmartReport AI simplifies your reporting workflows.

📩  Book Your FREE Demo!
 
Gmail: mankalisai274@gmail.com
Instagram:  https://www.instagram.com/saikrishna_1706?jplx=MTU3eWVneDJlc3RkMg%3D%3D
LinkedIn: www.linkedin.com/in/saikrishna992
Youtube: https://youtube.com/@Mankali-um1mq?si=EegyEKI7HUb6ywPo

🚀 SmartReport AI | Automate Reports. Unlock Insights. Grow Faster.
>>>>>>> 52169b70b73ff4d78685162aa215465c2cf57d66
