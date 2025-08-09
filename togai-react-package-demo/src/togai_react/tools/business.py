"""Business intelligence tools for data analysis and reporting."""

import json
import os
from typing import List, Dict, Any
from datetime import datetime
from ..core.types import Tool, ToolResult


class ProductSearchTool(Tool):
    """Tool for searching and analyzing product catalog data."""

    def __init__(self, data_file: str = "data/products.json"):
        self.data_file = data_file
        self._products = None

    @property
    def name(self) -> str:
        return "product_search"

    @property
    def description(self) -> str:
        return """e.g. product_search: category=Software OR product_search: top_revenue
Searches product catalog and returns product information. 
Supports queries by category, price range, top performers, etc."""

    def _load_products(self) -> List[Dict[str, Any]]:
        """Load products data from JSON file."""
        if self._products is None:
            if os.path.exists(self.data_file):
                with open(self.data_file, "r") as f:
                    self._products = json.load(f)
            else:
                self._products = []
        return self._products

    def execute(self, input_str: str) -> ToolResult:
        try:
            products = self._load_products()
            query = input_str.strip().lower()

            if not products:
                return ToolResult(
                    success=False, error_message="No product data available"
                )

            # Parse different query types
            if "category=" in query:
                category = query.split("category=")[1].split()[0]
                filtered_products = [
                    p
                    for p in products
                    if category.lower() in p.get("category", "").lower()
                ]
                result = {
                    "query": f"Products in category: {category}",
                    "count": len(filtered_products),
                    "products": filtered_products[:10],  # Limit to 10 results
                }

            elif "top_revenue" in query:
                sorted_products = sorted(
                    products, key=lambda x: x.get("revenue_ytd", 0), reverse=True
                )
                result = {
                    "query": "Top products by revenue",
                    "products": sorted_products[:5],
                }

            elif "top_sales" in query:
                sorted_products = sorted(
                    products, key=lambda x: x.get("sales_ytd", 0), reverse=True
                )
                result = {
                    "query": "Top products by sales volume",
                    "products": sorted_products[:5],
                }

            elif "price_range" in query:
                # Extract price range if specified
                try:
                    parts = query.split("price_range=")[1].split("-")
                    min_price = float(parts[0])
                    max_price = float(parts[1]) if len(parts) > 1 else float("inf")

                    filtered_products = [
                        p
                        for p in products
                        if min_price <= p.get("price", 0) <= max_price
                    ]
                    result = {
                        "query": f"Products in price range ${min_price}-${max_price}",
                        "count": len(filtered_products),
                        "products": filtered_products[:10],
                    }
                except (ValueError, IndexError):
                    return ToolResult(
                        success=False,
                        error_message="Invalid price range format. Use: price_range=min-max",
                    )

            else:
                # General search in product names and descriptions
                filtered_products = [
                    p
                    for p in products
                    if query in p.get("name", "").lower()
                    or query in p.get("description", "").lower()
                ]
                result = {
                    "query": f"Products matching: {query}",
                    "count": len(filtered_products),
                    "products": filtered_products[:10],
                }

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Product search error: {str(e)}"
            )


class CustomerAnalyticsTool(Tool):
    """Tool for customer data analysis and segmentation."""

    def __init__(self, data_file: str = "data/customers.json"):
        self.data_file = data_file
        self._customers = None

    @property
    def name(self) -> str:
        return "customer_analytics"

    @property
    def description(self) -> str:
        return """e.g. customer_analytics: segment_by_value OR customer_analytics: industry=Technology
Analyzes customer data and provides insights on segmentation, value, and behavior patterns."""

    def _load_customers(self) -> List[Dict[str, Any]]:
        """Load customers data from JSON file."""
        if self._customers is None:
            if os.path.exists(self.data_file):
                with open(self.data_file, "r") as f:
                    self._customers = json.load(f)
            else:
                self._customers = []
        return self._customers

    def execute(self, input_str: str) -> ToolResult:
        try:
            customers = self._load_customers()
            query = input_str.strip().lower()

            if not customers:
                return ToolResult(
                    success=False, error_message="No customer data available"
                )

            if "segment_by_value" in query:
                # Segment customers by lifetime value
                high_value = [
                    c for c in customers if c.get("lifetime_value", 0) > 500000
                ]
                medium_value = [
                    c
                    for c in customers
                    if 100000 <= c.get("lifetime_value", 0) <= 500000
                ]
                low_value = [
                    c for c in customers if c.get("lifetime_value", 0) < 100000
                ]

                result = {
                    "analysis": "Customer segmentation by lifetime value",
                    "segments": {
                        "high_value": {
                            "count": len(high_value),
                            "threshold": "> $500,000",
                            "customers": [c["name"] for c in high_value],
                        },
                        "medium_value": {
                            "count": len(medium_value),
                            "threshold": "$100,000 - $500,000",
                            "customers": [c["name"] for c in medium_value],
                        },
                        "low_value": {
                            "count": len(low_value),
                            "threshold": "< $100,000",
                            "customers": [c["name"] for c in low_value],
                        },
                    },
                }

            elif "industry=" in query:
                industry = query.split("industry=")[1].split()[0]
                filtered_customers = [
                    c
                    for c in customers
                    if industry.lower() in c.get("industry", "").lower()
                ]

                # Calculate industry metrics
                total_value = sum(
                    c.get("lifetime_value", 0) for c in filtered_customers
                )
                avg_satisfaction = (
                    sum(c.get("satisfaction_score", 0) for c in filtered_customers)
                    / len(filtered_customers)
                    if filtered_customers
                    else 0
                )

                result = {
                    "analysis": f"Customers in {industry} industry",
                    "count": len(filtered_customers),
                    "total_lifetime_value": total_value,
                    "average_satisfaction": round(avg_satisfaction, 2),
                    "customers": [
                        {
                            "name": c["name"],
                            "lifetime_value": c.get("lifetime_value", 0),
                            "satisfaction_score": c.get("satisfaction_score", 0),
                        }
                        for c in filtered_customers
                    ],
                }

            elif "top_customers" in query:
                sorted_customers = sorted(
                    customers, key=lambda x: x.get("lifetime_value", 0), reverse=True
                )[:10]

                result = {
                    "analysis": "Top 10 customers by lifetime value",
                    "customers": [
                        {
                            "name": c["name"],
                            "industry": c.get("industry", "N/A"),
                            "lifetime_value": c.get("lifetime_value", 0),
                            "total_orders": c.get("total_orders", 0),
                            "satisfaction_score": c.get("satisfaction_score", 0),
                        }
                        for c in sorted_customers
                    ],
                }

            else:
                # General customer search
                filtered_customers = [
                    c
                    for c in customers
                    if query in c.get("name", "").lower()
                    or query in c.get("industry", "").lower()
                ]

                result = {
                    "analysis": f"Customers matching: {query}",
                    "count": len(filtered_customers),
                    "customers": filtered_customers[:5],
                }

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Customer analytics error: {str(e)}"
            )


class SalesAnalyticsTool(Tool):
    """Tool for sales data analysis and reporting."""

    def __init__(
        self,
        sales_file: str = "data/sales.json",
        products_file: str = "data/products.json",
        customers_file: str = "data/customers.json",
    ):
        self.sales_file = sales_file
        self.products_file = products_file
        self.customers_file = customers_file
        self._sales = None
        self._products = None
        self._customers = None

    @property
    def name(self) -> str:
        return "sales_analytics"

    @property
    def description(self) -> str:
        return """e.g. sales_analytics: monthly_trends OR sales_analytics: top_performers
Analyzes sales data and generates insights on revenue, trends, and performance metrics."""

    def _load_data(self):
        """Load all required data files."""
        if self._sales is None:
            if os.path.exists(self.sales_file):
                with open(self.sales_file, "r") as f:
                    self._sales = json.load(f)
            else:
                self._sales = []

        if self._products is None:
            if os.path.exists(self.products_file):
                with open(self.products_file, "r") as f:
                    self._products = json.load(f)
            else:
                self._products = []

        if self._customers is None:
            if os.path.exists(self.customers_file):
                with open(self.customers_file, "r") as f:
                    self._customers = json.load(f)
            else:
                self._customers = []

    def execute(self, input_str: str) -> ToolResult:
        try:
            self._load_data()
            query = input_str.strip().lower()

            if not self._sales:
                return ToolResult(
                    success=False, error_message="No sales data available"
                )

            if "monthly_trends" in query:
                # Analyze monthly sales trends
                monthly_data = {}
                for sale in self._sales:
                    order_date = sale.get("order_date", "")
                    if order_date:
                        month = order_date[:7]  # YYYY-MM format
                        if month not in monthly_data:
                            monthly_data[month] = {"revenue": 0, "orders": 0}
                        monthly_data[month]["revenue"] += sale.get("final_amount", 0)
                        monthly_data[month]["orders"] += 1

                result = {
                    "analysis": "Monthly sales trends",
                    "period": f"{min(monthly_data.keys())} to {max(monthly_data.keys())}",
                    "monthly_data": monthly_data,
                    "total_revenue": sum(
                        data["revenue"] for data in monthly_data.values()
                    ),
                    "total_orders": sum(
                        data["orders"] for data in monthly_data.values()
                    ),
                }

            elif "top_performers" in query:
                # Find top performing sales reps
                rep_performance = {}
                for sale in self._sales:
                    rep = sale.get("sales_rep", "Unknown")
                    if rep not in rep_performance:
                        rep_performance[rep] = {"revenue": 0, "orders": 0}
                    rep_performance[rep]["revenue"] += sale.get("final_amount", 0)
                    rep_performance[rep]["orders"] += 1

                sorted_reps = sorted(
                    rep_performance.items(), key=lambda x: x[1]["revenue"], reverse=True
                )

                result = {
                    "analysis": "Top performing sales representatives",
                    "top_performers": [
                        {
                            "name": rep,
                            "total_revenue": data["revenue"],
                            "total_orders": data["orders"],
                            "avg_deal_size": (
                                round(data["revenue"] / data["orders"], 2)
                                if data["orders"] > 0
                                else 0
                            ),
                        }
                        for rep, data in sorted_reps[:5]
                    ],
                }

            elif "product_performance" in query:
                # Analyze product sales performance
                product_performance = {}
                for sale in self._sales:
                    product_id = sale.get("product_id", "")
                    if product_id not in product_performance:
                        product_performance[product_id] = {
                            "revenue": 0,
                            "quantity": 0,
                            "orders": 0,
                        }
                    product_performance[product_id]["revenue"] += sale.get(
                        "final_amount", 0
                    )
                    product_performance[product_id]["quantity"] += sale.get(
                        "quantity", 0
                    )
                    product_performance[product_id]["orders"] += 1

                # Enrich with product names
                product_dict = {p["id"]: p["name"] for p in self._products}

                sorted_products = sorted(
                    product_performance.items(),
                    key=lambda x: x[1]["revenue"],
                    reverse=True,
                )

                result = {
                    "analysis": "Product sales performance",
                    "top_products": [
                        {
                            "product_id": product_id,
                            "product_name": product_dict.get(product_id, "Unknown"),
                            "total_revenue": data["revenue"],
                            "units_sold": data["quantity"],
                            "orders": data["orders"],
                        }
                        for product_id, data in sorted_products[:10]
                    ],
                }

            elif "regional_analysis" in query:
                # Analyze sales by region
                regional_data = {}
                for sale in self._sales:
                    region = sale.get("region", "Unknown")
                    if region not in regional_data:
                        regional_data[region] = {"revenue": 0, "orders": 0}
                    regional_data[region]["revenue"] += sale.get("final_amount", 0)
                    regional_data[region]["orders"] += 1

                result = {
                    "analysis": "Sales performance by region",
                    "regional_breakdown": regional_data,
                    "top_region": max(
                        regional_data.items(), key=lambda x: x[1]["revenue"]
                    )[0],
                }

            else:
                # General sales summary
                total_revenue = sum(sale.get("final_amount", 0) for sale in self._sales)
                total_orders = len(self._sales)
                avg_order_value = (
                    total_revenue / total_orders if total_orders > 0 else 0
                )

                result = {
                    "analysis": "Overall sales summary",
                    "total_revenue": total_revenue,
                    "total_orders": total_orders,
                    "average_order_value": round(avg_order_value, 2),
                    "date_range": {
                        "from": min(sale.get("order_date", "") for sale in self._sales),
                        "to": max(sale.get("order_date", "") for sale in self._sales),
                    },
                }

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Sales analytics error: {str(e)}"
            )


class ReportGeneratorTool(Tool):
    """Tool for generating formatted reports from data."""

    @property
    def name(self) -> str:
        return "generate_report"

    @property
    def description(self) -> str:
        return """e.g. generate_report: {"title": "Q3 Analysis", "data": {...}}
Generates a formatted JSON report from provided data and saves it to the reports directory."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            # Parse input as JSON if possible
            try:
                report_data = json.loads(input_str)
            except json.JSONDecodeError:
                # If not JSON, treat as simple text
                report_data = {
                    "content": input_str,
                    "generated_at": datetime.now().isoformat(),
                }

            # Add metadata
            report_data.update(
                {
                    "generated_at": datetime.now().isoformat(),
                    "generated_by": "togai-react-agent",
                    "format_version": "1.0",
                }
            )

            # Create reports directory if it doesn't exist
            reports_dir = "reports"
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)

            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.json"
            filepath = os.path.join(reports_dir, filename)

            # Save report
            with open(filepath, "w") as f:
                json.dump(report_data, f, indent=2)

            result = {
                "report_saved": True,
                "filename": filename,
                "filepath": filepath,
                "size_bytes": os.path.getsize(filepath),
                "report_data": report_data,
            }

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Report generation error: {str(e)}"
            )
