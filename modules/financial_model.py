def get_financial_model_data():
    return {
        "module": "Financial Model / ROI",
        "pricing_tiers": [
            {
                "name": "Starter",
                "price": 99,
                "currency": "USD",
                "billing": "month",
                "color": "#4F46E5",
                "features": [
                    "AI Customer Support (up to 500 conversations/mo)",
                    "Shopify Integration",
                    "Basic Analytics Dashboard",
                    "Email Support"
                ],
                "target": "Small stores < $100K/year revenue"
            },
            {
                "name": "Growth",
                "price": 399,
                "currency": "USD",
                "billing": "month",
                "color": "#059669",
                "popular": True,
                "features": [
                    "Everything in Starter",
                    "Unlimited AI Conversations",
                    "Inventory Forecasting Module",
                    "WhatsApp Integration",
                    "Priority Support + Onboarding"
                ],
                "target": "D2C brands $100K–$5M revenue"
            },
            {
                "name": "Enterprise",
                "price": 1499,
                "currency": "USD",
                "billing": "month",
                "color": "#DC2626",
                "features": [
                    "Everything in Growth",
                    "Personalized Recommendations Engine",
                    "Custom AI Model Training",
                    "Dedicated Account Manager",
                    "SLA: 99.9% uptime guarantee",
                    "Multi-store support"
                ],
                "target": "Marketplaces $5M+ revenue"
            }
        ],
        "revenue_projections": [
            {"year": "Year 1", "customers": 150, "avg_mrr": 180, "arr": 324000, "growth": "—"},
            {"year": "Year 2", "customers": 520, "avg_mrr": 280, "arr": 1747200, "growth": "+439%"},
            {"year": "Year 3", "customers": 1200, "avg_mrr": 410, "arr": 5904000, "growth": "+238%"}
        ],
        "cost_structure": {
            "year1": [
                {"category": "Engineering Team", "amount": 180000, "note": "5 engineers @ $36K avg"},
                {"category": "AI/API Costs (OpenAI, AWS)", "amount": 48000, "note": "$4K/month"},
                {"category": "Marketing & Sales", "amount": 36000, "note": "$3K/month"},
                {"category": "Infrastructure (AWS)", "amount": 24000, "note": "$2K/month"},
                {"category": "Legal & Admin", "amount": 12000, "note": "One-time + recurring"},
                {"category": "Total OpEx Year 1", "amount": 300000, "note": "", "is_total": True}
            ]
        },
        "roi_for_merchant": {
            "title": "ROI for a Typical $500K/Year E-commerce Store",
            "investment": 399,
            "investment_label": "ShopMind AI Growth Plan/month ($4,788/year)",
            "benefits": [
                {"item": "Reduced support staff cost (1 FTE saved)", "annual_value": 18000},
                {"item": "Revenue increase from recommendations (35% uplift on 5% of sales)", "annual_value": 8750},
                {"item": "Inventory savings (stockout reduction)", "annual_value": 12500},
                {"item": "Customer retention improvement (5% increase)", "annual_value": 25000}
            ],
            "total_benefit": 64250,
            "roi_percentage": "1,242%",
            "payback_months": 0.9
        },
        "break_even": {
            "month": "Month 14",
            "cumulative_revenue": "$420,000",
            "cumulative_costs": "$412,000",
            "note": "Based on conservative customer acquisition of 15 new merchants/month"
        },
        "funding_ask": {
            "amount": "$350,000",
            "use_of_funds": [
                {"category": "Product Development", "pct": 55, "amount": 192500},
                {"category": "Marketing & Customer Acquisition", "pct": 25, "amount": 87500},
                {"category": "Infrastructure & Operations", "pct": 12, "amount": 42000},
                {"category": "Legal, Admin, Contingency", "pct": 8, "amount": 28000}
            ]
        }
    }
