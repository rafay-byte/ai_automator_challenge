def get_market_analysis_data():
    return {
        "module": "Market Analysis",
        "market_overview": {
            "global_ecommerce": "$6.3 Trillion",
            "ai_ecommerce_market": "$22.6 Billion by 2032",
            "cagr": "14.8% CAGR",
            "sme_count": "26 Million SME e-commerce stores globally"
        },
        "target_customers": [
            {
                "segment": "Small E-commerce Businesses",
                "size": "1–50 employees",
                "revenue_range": "$50K – $1M/year",
                "geography": "Pakistan, GCC, South Asia",
                "pain_points": [
                    "Cannot afford full customer support teams",
                    "Manually manage inventory via spreadsheets",
                    "No personalization capability"
                ],
                "willingness_to_pay": "$99–$299/month",
                "priority": "High"
            },
            {
                "segment": "Mid-Size D2C Brands",
                "size": "50–500 employees",
                "revenue_range": "$1M – $20M/year",
                "geography": "US, UK, UAE, Pakistan",
                "pain_points": [
                    "High customer acquisition costs",
                    "Low repeat purchase rates (< 20%)",
                    "Fragmented tech stack"
                ],
                "willingness_to_pay": "$499–$1,499/month",
                "priority": "Medium"
            },
            {
                "segment": "Online Marketplaces",
                "size": "500+ employees",
                "revenue_range": "$20M+/year",
                "geography": "Global",
                "pain_points": [
                    "Multi-vendor inventory chaos",
                    "Scale support without headcount",
                    "Cross-sell across massive catalog"
                ],
                "willingness_to_pay": "$2,000–$10,000/month",
                "priority": "Low (future)"
            }
        ],
        "competitors": [
            {"name": "Gorgias", "strength": "Support automation", "weakness": "No inventory AI", "price": "$10/month+"},
            {"name": "Klaviyo", "strength": "Email marketing AI", "weakness": "No support/inventory", "price": "$45/month+"},
            {"name": "Linnworks", "strength": "Inventory management", "weakness": "No AI or support", "price": "$499/month+"},
            {"name": "ShopMind AI", "strength": "All-in-one AI platform", "weakness": "New entrant", "price": "$99/month+"}
        ],
        "why_now": [
            "GPT-4 API costs dropped 10x since 2022 — AI is now affordable for SMEs",
            "E-commerce in Pakistan grew 40% YoY in 2024 (SBP Report)",
            "75% of consumers expect instant support responses (Zendesk 2024)",
            "Shopify reached 4.6M merchants — massive addressable integration base",
            "Only 12% of SME e-commerce stores use any AI automation today"
        ],
        "tam_sam_som": {
            "TAM": {"value": "$22.6B", "desc": "Global AI in E-commerce market by 2032"},
            "SAM": {"value": "$850M", "desc": "SME-focused AI automation tools (South Asia + GCC)"},
            "SOM": {"value": "$8.5M", "desc": "Realistic 3-year target revenue (Year 3)"}
        }
    }
