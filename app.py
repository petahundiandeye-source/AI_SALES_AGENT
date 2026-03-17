import streamlit as st

from agents.research_agent import ResearchAgent
from agents.competitor_agent import CompetitorAgent
from agents.sales_agent import SalesStrategyAgent

research_agent = ResearchAgent()
competitor_agent = CompetitorAgent()
sales_agent = SalesStrategyAgent()

st.title("AI Sales Assistant Prototype")

st.subheader("Sales Input Form")

product_name = st.text_input("Product Name")
company_url = st.text_input("Company URL")
category = st.text_input("Product Category")
value_prop = st.text_input("Value Proposition")
target_customer = st.text_input("Target Customer")

competitors = st.text_area(
    "Competitor URLs (comma separated)"
)

if st.button("Generate Sales Intelligence"):

    with st.spinner("Researching company..."):

        company_data = research_agent.analyze_company(company_url)

    competitor_urls = [c.strip() for c in competitors.split(",")]

    competitor_data = competitor_agent.analyze_competitors(competitor_urls)

    with st.spinner("Generating report..."):

        report = sales_agent.generate_report(
            product_name,
            category,
            value_prop,
            target_customer,
            company_data,
            competitor_data
        )

    st.subheader("Sales Intelligence Report")

    st.write(report)