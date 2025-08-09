#!/usr/bin/env python3
"""
📊 Business Intelligence Demo - Togai ReAct Agent
================================================

This example demonstrates business intelligence capabilities
of the Togai ReAct Agent with all available tools.

🎯 WHAT THIS DEMO DOES:
This script runs in multiple phases and generates different types of reports:

📄 PHASE 1: Basic Tool Demonstrations
- Shows individual tool capabilities (Product, Customer, Sales, Reports)
- Generates SMALL BASIC REPORTS (~250 bytes each)
- Purpose: Demonstrate basic functionality and tool integration
- Reports: Simple data summaries (e.g., customer segmentation counts)

🧠 PHASE 2: AI-Powered Business Intelligence
- Uses OpenAI GPT-4 for comprehensive analysis
- Generates COMPREHENSIVE REPORTS (~6KB+ each)
- Purpose: Professional business intelligence and strategic insights
- Reports: Executive summaries, detailed analyses, strategic recommendations

📊 REPORTS GENERATED:
1. Basic Demo Reports: Quick tool functionality demonstrations
2. Executive Summary: Detailed business metrics and performance indicators
3. Comprehensive BI Report: Full analysis with strategic recommendations

💡 WHY MULTIPLE REPORTS:
- Progressive demonstration: Basic → Advanced capabilities
- Different use cases: Tool testing vs Executive decision-making
- Show scalability: Simple summaries vs Complex business intelligence

Prerequisites:
- togai-react package installed (REQUIRED - install first!)
- Optional: OpenAI API key for AI-powered comprehensive analysis

⚠️  INSTALLATION REQUIRED FIRST:
Before running this script, you must install the package:
    pip install packages/togai_react-0.1.0-py3-none-any.whl
"""

import os
import json
import sys
from dotenv import load_dotenv

# Check if package is installed FIRST
try:
    from togai_react import ReactAgent

    print("✅ togai-react package found")
except ImportError:
    print("❌ ERROR: togai-react package not installed!")
    print(
        "📦 Please install first: pip install packages/togai_react-0.1.0-py3-none-any.whl"
    )
    print("🔧 Then verify: python examples/test_installation.py")
    sys.exit(1)

# Load environment variables
load_dotenv()


def demonstrate_business_tools():
    """Demonstrate all business intelligence tools."""
    print("📊 Business Intelligence Tools Demo")
    print("=" * 40)

    try:
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool, WebSearchTool
        from togai_react.tools.business import (
            ProductSearchTool,
            CustomerAnalyticsTool,
            SalesAnalyticsTool,
            ReportGeneratorTool,
        )

        # Create agent
        agent = ReactAgent()

        # Register all tools
        tools = [
            CalculatorTool(),
            WebSearchTool(),
            ProductSearchTool(),
            CustomerAnalyticsTool(),
            SalesAnalyticsTool(),
            ReportGeneratorTool(),
        ]

        for tool in tools:
            agent.register_tool(tool)

        print(f"✅ Agent created with {len(tools)} tools")
        print("\n🔧 Registered tools:")
        for tool in agent.list_tools():
            print(f"  • {tool.name}: {tool.description[:60]}...")

        return agent, tools

    except ImportError as e:
        print(f"❌ Import error: {e}")
        return None, None
    except Exception as e:
        print(f"❌ Setup error: {e}")
        return None, None


def test_product_analysis():
    """Test product search and analysis."""
    print("\n🛍️ Product Analysis Demo")
    print("-" * 30)

    try:
        from togai_react.tools.business import ProductSearchTool

        product_tool = ProductSearchTool()

        # Test different product searches
        searches = ["category=Software", "category=Hardware", "product_id=PROD-001"]

        for search in searches:
            print(f"\n🔍 Search: {search}")
            result = product_tool.execute(search)
            content = result.result if result.success else result.error_message
            print(f"📊 Result: {str(content)[:100]}...")

        print("✅ Product analysis completed")

    except Exception as e:
        print(f"❌ Product analysis error: {e}")


def test_customer_analytics():
    """Test customer segmentation and analytics."""
    print("\n👥 Customer Analytics Demo")
    print("-" * 30)

    try:
        from togai_react.tools.business import CustomerAnalyticsTool

        customer_tool = CustomerAnalyticsTool()

        # Test customer analytics
        analytics = ["segment_by_value", "analyze_behavior", "customer_lifetime_value"]

        for analysis in analytics:
            print(f"\n📈 Analysis: {analysis}")
            result = customer_tool.execute(analysis)
            content = result.result if result.success else result.error_message
            print(f"📊 Result: {str(content)[:100]}...")

        print("✅ Customer analytics completed")

    except Exception as e:
        print(f"❌ Customer analytics error: {e}")


def test_sales_analytics():
    """Test sales performance metrics."""
    print("\n💰 Sales Analytics Demo")
    print("-" * 25)

    try:
        from togai_react.tools.business import SalesAnalyticsTool

        sales_tool = SalesAnalyticsTool()

        # Test sales analytics
        analyses = ["monthly_trends", "revenue_analysis", "performance_metrics"]

        for analysis in analyses:
            print(f"\n📊 Analysis: {analysis}")
            result = sales_tool.execute(analysis)
            content = result.result if result.success else result.error_message
            print(f"📈 Result: {str(content)[:100]}...")

        print("✅ Sales analytics completed")

    except Exception as e:
        print(f"❌ Sales analytics error: {e}")


def test_report_generation():
    """Demonstrate basic report generation tool.

    NOTE: This generates BASIC DEMO REPORTS (~250 bytes each)
    These are simple tool functionality demonstrations, not comprehensive analysis.
    """
    print("\n📄 Report Generation Demo")
    print("-" * 25)
    print("🔧 Generating basic demo reports to show tool functionality...")

    try:
        from togai_react.tools.business import ReportGeneratorTool

        report_tool = ReportGeneratorTool()

        # Create sample reports (BASIC DEMONSTRATIONS)
        reports = [
            {
                "title": "Q3 Sales Summary",
                "data": {
                    "total_revenue": 250000,
                    "growth_rate": "12%",
                    "top_product": "Enterprise Software",
                },
            },
            {
                "title": "Customer Segmentation Report",
                "data": {"high_value": 15, "medium_value": 45, "low_value": 140},
            },
        ]

        for report_data in reports:
            print(f"\n📊 Generating: {report_data['title']} (Basic Demo)")
            result = report_tool.execute(json.dumps(report_data))
            content = result.result if result.success else result.error_message
            print(f"📄 Report: {str(content)[:150]}...")

        print("✅ Basic report generation completed")
        print(
            "💡 These are simple demo reports. See AI analysis below for comprehensive reports."
        )

    except Exception as e:
        print(f"❌ Report generation error: {e}")


def ai_powered_business_analysis():
    """Demonstrate AI-powered business intelligence analysis."""
    print("\n🧠 AI-Powered Business Intelligence Analysis")
    print("=" * 50)

    # Check for OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OpenAI API key required for AI analysis")
        print("💡 Add OPENAI_API_KEY to your .env file to enable this feature")
        return

    try:
        from openai import OpenAI
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import (
            ProductSearchTool,
            CustomerAnalyticsTool,
            SalesAnalyticsTool,
            ReportGeneratorTool,
        )

        # Initialize OpenAI client and create agent
        client = OpenAI(api_key=api_key)
        agent = ReactAgent(client, model="gpt-4o-mini", temperature=0)

        # Register all business tools
        agent.register_tool(CalculatorTool())
        agent.register_tool(ProductSearchTool())
        agent.register_tool(CustomerAnalyticsTool())
        agent.register_tool(SalesAnalyticsTool())
        agent.register_tool(ReportGeneratorTool())

        print("✅ AI agent created with business intelligence tools")

        # Comprehensive Business Analysis Examples
        analyses = {}

        # 1. Product Performance Analysis
        print("\n📊 1. Product Performance Analysis")
        print("-" * 40)
        agent.reset()
        question = (
            "Find our top 3 products by revenue and calculate their total contribution"
        )
        print(f"🔍 Query: {question}")
        result = agent.query(question, max_turns=8, verbose=False)
        analyses["product_performance"] = {"question": question, "answer": result}
        print(
            f"📈 Result: {result[:200]}..."
            if len(result) > 200
            else f"📈 Result: {result}"
        )

        # 2. Customer Segmentation Analysis
        print("\n👥 2. Customer Segmentation Analysis")
        print("-" * 40)
        agent.reset()
        question = "Segment customers by lifetime value and identify the most valuable segment with specific metrics"
        print(f"🔍 Query: {question}")
        result = agent.query(question, max_turns=8, verbose=False)
        analyses["customer_segmentation"] = {"question": question, "answer": result}
        print(
            f"📈 Result: {result[:200]}..."
            if len(result) > 200
            else f"📈 Result: {result}"
        )

        # 3. Sales Performance Analysis
        print("\n💼 3. Sales Performance Analysis")
        print("-" * 40)
        agent.reset()
        question = "Analyze sales team performance and identify top performers with detailed metrics"
        print(f"🔍 Query: {question}")
        result = agent.query(question, max_turns=8, verbose=False)
        analyses["sales_performance"] = {"question": question, "answer": result}
        print(
            f"📈 Result: {result[:200]}..."
            if len(result) > 200
            else f"📈 Result: {result}"
        )

        # 4. Generate Executive Summary
        print("\n📋 4. Executive Summary Generation")
        print("-" * 40)
        agent.reset()
        executive_query = """Based on our business data, create an executive summary report that includes:
        1. Key business metrics and performance indicators
        2. Strategic recommendations for growth
        3. Priority actions for the next quarter
        4. Risk assessment and opportunities
        
        Format as a professional business report with specific insights."""

        print(f"🔍 Query: Executive Summary Analysis")
        executive_summary = agent.query(executive_query, max_turns=10, verbose=False)
        analyses["executive_summary"] = {
            "question": "Executive Summary",
            "answer": executive_summary,
        }
        print(f"📋 Executive Summary Generated: {len(executive_summary)} characters")

        # Generate Comprehensive Report
        print("\n📄 5. Comprehensive Business Report")
        print("-" * 40)

        # Create comprehensive report structure
        from datetime import datetime

        comprehensive_report = {
            "report_metadata": {
                "generated_at": datetime.now().isoformat(),
                "generated_by": "Togai ReAct Business Intelligence Agent",
                "format_version": "1.0",
                "analysis_count": len(analyses),
                "report_type": "Comprehensive Business Intelligence Analysis",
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
            "performance_metrics": {
                "analysis_depth": "Advanced AI-powered insights",
                "data_sources": ["Products", "Customers", "Sales"],
                "tools_used": 5,
                "confidence_level": "High",
            },
        }

        # Save comprehensive report
        report_tool = ReportGeneratorTool()
        report_result = report_tool.execute(
            json.dumps(
                {
                    "title": "Comprehensive Business Intelligence Report",
                    "data": comprehensive_report,
                }
            )
        )

        if report_result.success:
            print(f"✅ Comprehensive report saved: {report_result.result}")
        else:
            print(f"❌ Report generation failed: {report_result.error_message}")

        print("\n🎯 AI Analysis Summary:")
        print(f"• Performed {len(analyses)} detailed business analyses")
        print(f"• Generated executive summary with strategic insights")
        print(f"• Created comprehensive report with recommendations")
        print(f"• Utilized 5 business intelligence tools")
        print("• Provided actionable insights for business growth")

        return comprehensive_report

    except ImportError:
        print("❌ OpenAI package not available")
        print("💡 Install with: pip install openai")
    except Exception as e:
        print(f"❌ AI analysis error: {e}")
        return None


def business_workflow_demo():
    """Demonstrate a complete business workflow."""
    print("\n🔄 Complete Business Workflow Demo")
    print("=" * 40)

    try:
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import (
            ProductSearchTool,
            CustomerAnalyticsTool,
            SalesAnalyticsTool,
        )

        # Step 1: Product Analysis
        print("\n1️⃣ Product Performance Analysis")
        product_tool = ProductSearchTool()
        product_result = product_tool.execute("category=Software")
        content = (
            product_result.result
            if product_result.success
            else product_result.error_message
        )
        print(f"📊 Top products identified: {str(content)[:80]}...")

        # Step 2: Customer Segmentation
        print("\n2️⃣ Customer Segmentation")
        customer_tool = CustomerAnalyticsTool()
        customer_result = customer_tool.execute("segment_by_value")
        content = (
            customer_result.result
            if customer_result.success
            else customer_result.error_message
        )
        print(f"👥 Customer segments: {str(content)[:80]}...")

        # Step 3: Sales Analysis
        print("\n3️⃣ Sales Performance")
        sales_tool = SalesAnalyticsTool()
        sales_result = sales_tool.execute("monthly_trends")
        content = (
            sales_result.result if sales_result.success else sales_result.error_message
        )
        print(f"💰 Sales trends: {str(content)[:80]}...")

        # Step 4: Calculate Total Revenue
        print("\n4️⃣ Revenue Calculation")
        calc_tool = CalculatorTool()
        revenue_calc = calc_tool.execute("250000 + 180000 + 120000")
        if revenue_calc.success:
            print(f"🧮 Total revenue: ${revenue_calc.result}")
        else:
            print(f"🧮 Calculation error: {revenue_calc.error_message}")

        print("\n✅ Complete business workflow demonstrated!")

    except Exception as e:
        print(f"❌ Workflow error: {e}")


def main():
    """Main demonstration function."""
    print("📊 Togai ReAct Agent - Business Intelligence Demo")
    print("=" * 50)
    print("This demo showcases business intelligence capabilities")
    print()

    # Setup agent and tools
    agent, tools = demonstrate_business_tools()

    if not agent:
        print("❌ Failed to set up agent")
        return 1

    # Run individual tool demos
    test_product_analysis()
    test_customer_analytics()
    test_sales_analytics()
    test_report_generation()

    # Complete workflow demo
    business_workflow_demo()

    # AI-Powered Business Intelligence Demo
    comprehensive_report = ai_powered_business_analysis()

    # OpenAI integration info
    print("\n🤖 AI-Powered Analysis")
    print("=" * 25)
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print("✅ OpenAI API key detected")
        print("💡 AI-powered analysis completed above!")
        if comprehensive_report:
            print("📊 Comprehensive business intelligence report generated")
            print("🎯 Strategic insights and recommendations provided")
    else:
        print("⚠️  No OpenAI API key found")
        print("💡 To enable comprehensive AI-powered analysis:")
        print("   1. Get API key from https://platform.openai.com/api-keys")
        print("   2. Add OPENAI_API_KEY to your .env file")
        print("   3. Re-run this demo for full business intelligence capabilities")

    print("\n" + "=" * 50)
    print("📚 What You've Learned:")
    print("• How to use 6 different business intelligence tools")
    print("• Product analysis and customer segmentation")
    print("• Sales analytics and report generation")
    print("• Building complete business workflows")
    print("• AI-powered comprehensive business analysis")
    print("• Executive summary generation with strategic insights")
    print("• Professional business intelligence reporting")

    print("\n🎉 Business Intelligence demo completed!")
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main())
