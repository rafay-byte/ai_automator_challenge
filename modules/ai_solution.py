def get_ai_solution_data():
    return {
        "module": "AI Solution & Tech Stack",
        "overview": "ShopMind AI leverages a microservices architecture powered by large language models, predictive ML algorithms, and real-time event streaming to automate e-commerce operations end-to-end.",
        "pillars": [
            {
                "id": 1,
                "name": "AI Customer Support Engine",
                "icon": "💬",
                "color": "#4F46E5",
                "description": "A GPT-4 powered conversational AI that handles order tracking, returns, product FAQs, and complaint resolution 24/7 across web chat, email, and WhatsApp.",
                "tools": ["OpenAI GPT-4 Turbo", "LangChain", "Twilio (WhatsApp)", "Zendesk API", "Redis (session cache)"],
                "steps": [
                    "Customer sends query via chat/email/WhatsApp",
                    "NLP engine classifies intent (order, return, product, complaint)",
                    "GPT-4 generates context-aware response using order database",
                    "If unresolved, escalated to human agent with full context",
                    "Feedback loop retrains intent classifier monthly"
                ]
            },
            {
                "id": 2,
                "name": "Smart Inventory Forecaster",
                "icon": "📦",
                "color": "#059669",
                "description": "An ML-powered demand forecasting system that predicts stock requirements 30–90 days ahead, triggers auto-reorder, and prevents stockouts or overstock.",
                "tools": ["Prophet (Meta)", "XGBoost", "Apache Kafka", "PostgreSQL", "Celery + Redis"],
                "steps": [
                    "Sales, seasonality, and supplier data ingested daily via Kafka",
                    "XGBoost model forecasts demand per SKU per region",
                    "Prophet adds seasonal trend decomposition",
                    "System computes reorder point and EOQ automatically",
                    "PO generated and sent to supplier via API"
                ]
            },
            {
                "id": 3,
                "name": "Personalized Sales Recommender",
                "icon": "🛒",
                "color": "#DC2626",
                "description": "A real-time recommendation engine that analyzes customer behavior, purchase history, and browsing patterns to deliver hyper-personalized product suggestions.",
                "tools": ["Collaborative Filtering (ALS)", "TensorFlow", "Elasticsearch", "FastAPI", "Segment CDP"],
                "steps": [
                    "User events (clicks, cart, purchase) streamed to Segment",
                    "Collaborative filtering model computes user-item similarity",
                    "Real-time embeddings served via Elasticsearch vector search",
                    "Recommendations injected into homepage, product page, email",
                    "A/B test framework continuously optimizes CTR and conversion"
                ]
            }
        ],
        "tech_stack": {
            "ai_ml": ["OpenAI GPT-4 Turbo", "LangChain", "TensorFlow 2.x", "XGBoost", "Prophet", "Scikit-learn"],
            "backend": ["Python 3.11", "FastAPI", "Flask", "Celery", "Apache Kafka"],
            "database": ["PostgreSQL 15", "Redis 7", "Pinecone (Vector DB)", "Elasticsearch 8"],
            "infrastructure": ["AWS (EC2, S3, RDS, Lambda)", "Docker + Kubernetes", "GitHub Actions CI/CD"],
            "integrations": ["Shopify API", "WooCommerce REST", "Stripe", "Twilio", "Zendesk", "Segment"]
        },
        "architecture_flow": [
            {"step": "1", "label": "Data Ingestion", "detail": "Real-time events via Kafka + REST APIs"},
            {"step": "2", "label": "Processing Layer", "detail": "Python microservices + Celery workers"},
            {"step": "3", "label": "AI/ML Models", "detail": "GPT-4, XGBoost, TensorFlow inference"},
            {"step": "4", "label": "Action Triggers", "detail": "Automated POs, responses, recommendations"},
            {"step": "5", "label": "Analytics Dashboard", "detail": "Real-time KPIs and business insights"}
        ]
    }
