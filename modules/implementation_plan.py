def get_implementation_plan_data():
    return {
        "module": "Implementation Plan",
        "overview": "ShopMind AI will be built and deployed in three phases over 12 months, following an agile development methodology with bi-weekly sprints and continuous integration.",
        "phases": [
            {
                "id": 1,
                "name": "Phase 1: Foundation & MVP",
                "duration": "Month 1–3",
                "color": "#4F46E5",
                "goal": "Build core AI support chatbot and Shopify integration. Onboard 10 beta merchants.",
                "deliverables": [
                    "GPT-4 powered customer support chatbot (web + email)",
                    "Shopify app integration (orders, products, customers)",
                    "Merchant admin dashboard (chat logs, escalations)",
                    "Basic analytics: response time, resolution rate",
                    "Beta program: 10 free pilot stores"
                ],
                "team": ["2 Backend Engineers", "1 ML Engineer", "1 Frontend Developer", "1 Product Manager"],
                "milestones": ["Week 2: Shopify OAuth integration", "Week 6: Chatbot live on first store", "Week 12: 10 beta merchants live"]
            },
            {
                "id": 2,
                "name": "Phase 2: Inventory AI + Growth",
                "duration": "Month 4–8",
                "color": "#059669",
                "goal": "Launch inventory forecasting module. Expand to 100 paying customers.",
                "deliverables": [
                    "Demand forecasting engine (Prophet + XGBoost)",
                    "Automated reorder triggers via supplier APIs",
                    "WooCommerce integration",
                    "Multi-channel support: WhatsApp (Twilio)",
                    "Subscription billing via Stripe",
                    "Customer success onboarding workflow"
                ],
                "team": ["3 Backend Engineers", "2 ML Engineers", "1 Data Engineer", "2 Frontend Devs", "1 Sales"],
                "milestones": ["Month 5: Inventory module beta", "Month 6: WhatsApp live", "Month 8: 100 paying merchants"]
            },
            {
                "id": 3,
                "name": "Phase 3: Recommender + Scale",
                "duration": "Month 9–12",
                "color": "#DC2626",
                "goal": "Launch personalized recommendation engine. Reach $500K ARR.",
                "deliverables": [
                    "Real-time product recommendation engine (TensorFlow ALS)",
                    "Email campaign personalization (Klaviyo integration)",
                    "Advanced analytics dashboard with ROI calculator",
                    "Enterprise-tier plan with SLA and dedicated support",
                    "Mobile app for merchant insights (React Native)"
                ],
                "team": ["4 Backend Engineers", "3 ML Engineers", "2 Data Engineers", "3 Frontend Devs", "2 Sales"],
                "milestones": ["Month 10: Recommendations live", "Month 11: Enterprise plan launch", "Month 12: $500K ARR"]
            }
        ],
        "platform_integrations": [
            {"platform": "Shopify", "method": "Public App (OAuth)", "data": "Orders, Products, Customers, Inventory", "timeline": "Phase 1"},
            {"platform": "WooCommerce", "method": "REST API + Webhooks", "data": "Orders, Stock, Customer history", "timeline": "Phase 2"},
            {"platform": "WhatsApp Business", "method": "Twilio API", "data": "Inbound/Outbound messages", "timeline": "Phase 2"},
            {"platform": "Stripe", "method": "Payment API", "data": "Billing, Subscriptions", "timeline": "Phase 2"},
            {"platform": "Zendesk", "method": "REST API", "data": "Ticket handoff, Agent context", "timeline": "Phase 2"},
            {"platform": "Klaviyo", "method": "REST API", "data": "Email personalization triggers", "timeline": "Phase 3"}
        ],
        "tech_workflow": {
            "title": "How It Connects Day-to-Day",
            "steps": [
                "Merchant installs ShopMind AI app from Shopify App Store",
                "OAuth authorization syncs store data (products, orders, customers)",
                "AI models train on historical data within 24 hours",
                "Chatbot widget goes live on storefront immediately",
                "Inventory model begins forecasting and alerts merchant via dashboard",
                "Recommendation widgets activate on product pages and emails",
                "Merchant monitors all KPIs in unified analytics dashboard"
            ]
        }
    }
