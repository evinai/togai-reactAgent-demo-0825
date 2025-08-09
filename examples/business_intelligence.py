#!/usr/bin/env python3
"""
Business Intelligence example using the Togai ReAct Agent.
Demonstrates advanced business tool usage and data analysis.
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

# Add the package to Python path for development
sys.path.insert(
    0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src")
)

from dotenv import load_dotenv
from openai import OpenAI

# Try importing from installed package first, then from local source
try:
    from togai_react import ReactAgent
    from togai_react.tools.business import (
        ProductSearchTool,
        CustomerAnalyticsTool,
        SalesAnalyticsTool,
    )
    from togai_react.tools.basic import CalculatorTool

    print("✅ Using installed togai_react package")
except ImportError:
    print("📦 Package not installed, using local source code")
    from togai_react.core.agent import ReactAgent
    from togai_react.tools.business import (
        ProductSearchTool,
        CustomerAnalyticsTool,
        SalesAnalyticsTool,
    )
    from togai_react.tools.basic import CalculatorTool


def setup_business_agent(data_dir: Path) -> ReactAgent:
    """Set up a business intelligence ReAct agent."""

    # Load environment variables
    load_dotenv()

    # Initialize OpenAI client
    client = OpenAI()

    # Create the agent
    agent = ReactAgent(client, model="gpt-4o-mini", temperature=0)

    # Register business tools with data directory
    agent.register_tool(ProductSearchTool(data_dir / "products.json"))
    agent.register_tool(CustomerAnalyticsTool(data_dir / "customers.json"))
    agent.register_tool(SalesAnalyticsTool(data_dir / "sales.json"))
    agent.register_tool(CalculatorTool())

    return agent


def run_business_analysis_examples(agent: ReactAgent) -> dict:
    """Run a series of business analysis examples."""

    analyses = {}

    # Example 1: Product Performance
    print("\n📊 Product Performance Analysis")
    print("-" * 40)
    agent.reset()
    question = (
        "Find our top 3 products by revenue and calculate their total contribution"
    )
    result = agent.query(question, verbose=True)
    analyses["product_performance"] = {"question": question, "answer": result}

    # Example 2: Customer Segmentation
    print("\n👥 Customer Segmentation Analysis")
    print("-" * 40)
    agent.reset()
    question = (
        "Segment customers by lifetime value and identify the most valuable segment"
    )
    result = agent.query(question, verbose=True)
    analyses["customer_segmentation"] = {"question": question, "answer": result}

    # Example 3: Sales Team Performance
    print("\n💼 Sales Team Performance")
    print("-" * 40)
    agent.reset()
    question = "Analyze sales team performance and identify top performers with metrics"
    result = agent.query(question, verbose=True)
    analyses["sales_performance"] = {"question": question, "answer": result}

    # Example 4: Technology Sector Analysis
    print("\n💻 Technology Sector Deep Dive")
    print("-" * 40)
    agent.reset()
    question = (
        "Analyze our Technology industry customers and recommend strategies for growth"
    )
    result = agent.query(question, verbose=True)
    analyses["technology_analysis"] = {"question": question, "answer": result}

    return analyses


def generate_executive_report(
    agent: ReactAgent, analyses: dict, output_dir: Path
) -> Path:
    """Generate an executive summary report."""

    print("\n📋 Generating Executive Report")
    print("-" * 40)

    # Create executive summary
    agent.reset()
    executive_query = """Based on all our previous analyses, create an executive summary report that includes:
    1. Key business metrics and performance indicators
    2. Strategic recommendations for each business area
    3. Priority actions for the next quarter
    4. Risk assessment and opportunities
    
    Format as a professional business report."""

    executive_summary = agent.query(executive_query, max_turns=10, verbose=True)

    # Create comprehensive report
    report = {
        "report_metadata": {
            "generated_at": datetime.now().isoformat(),
            "generated_by": "Togai ReAct Business Intelligence Agent",
            "format_version": "1.0",
            "analysis_count": len(analyses),
        },
        "executive_summary": executive_summary,
        "detailed_analyses": analyses,
        "recommendations": {
            "immediate_actions": [
                "Focus on high-value customer retention",
                "Optimize top-performing product lines",
                "Implement sales team best practices",
            ],
            "strategic_initiatives": [
                "Expand in Technology sector",
                "Develop customer success programs",
                "Implement data-driven decision making",
            ],
        },
    }

    # Save report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = output_dir / f"business_intelligence_report_{timestamp}.json"

    with open(report_path, "w") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"✅ Executive report saved to: {report_path}")
    return report_path


def main():
    """Main business intelligence demo."""

    print("🏢 Togai ReAct Agent - Business Intelligence Demo")
    print("=" * 60)

    # Setup paths
    base_dir = Path(__file__).parent.parent
    data_dir = base_dir / "data"
    reports_dir = base_dir / "reports"
    reports_dir.mkdir(exist_ok=True)

    # Check if data files exist
    required_files = ["products.json", "customers.json", "sales.json"]
    missing_files = [f for f in required_files if not (data_dir / f).exists()]

    if missing_files:
        print(f"❌ Missing data files: {missing_files}")
        print(f"📁 Expected data directory: {data_dir}")
        print("Please ensure all data files are present before running the demo.")
        return

    try:
        # Setup the business intelligence agent
        print("\n🤖 Setting up Business Intelligence Agent...")
        agent = setup_business_agent(data_dir)

        print("\n📋 Available Business Tools:")
        agent.list_tools()

        # Run business analysis examples
        print("\n🚀 Running Business Analysis Examples...")
        analyses = run_business_analysis_examples(agent)

        # Generate executive report
        report_path = generate_executive_report(agent, analyses, reports_dir)

        # Summary
        print("\n🎉 Business Intelligence Demo Complete!")
        print(f"📊 Analyses completed: {len(analyses)}")
        print(f"📄 Executive report: {report_path}")
        print(f"📁 Reports directory: {reports_dir}")

        # Display report summary
        print("\n📋 Report Summary:")
        for analysis_type, data in analyses.items():
            print(f"  ✅ {analysis_type.replace('_', ' ').title()}")

        print("\n💡 Next Steps:")
        print("  1. Review the generated executive report")
        print("  2. Implement recommended strategies")
        print("  3. Schedule regular automated reporting")
        print("  4. Integrate with existing BI tools")

    except Exception as e:
        print(f"❌ Error during demo: {e}")
        print("\nTroubleshooting:")
        print("  1. Check OpenAI API key is set")
        print("  2. Ensure all data files are present")
        print("  3. Verify package installation")


if __name__ == "__main__":
    main()
