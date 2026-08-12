"""Export manager for outputting analytics data in JSON, CSV, Excel, PDF, and Markdown formats."""

import csv
import json
from pathlib import Path
from typing import Dict, List, Any, Optional

import pandas as pd  # type: ignore
from reportlab.lib.pagesizes import letter  # type: ignore
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle  # type: ignore
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle  # type: ignore
from reportlab.lib import colors  # type: ignore

from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class ExportManager:
    """Handles exporting platform analytics metrics and reports to multiple file formats."""

    def __init__(self, output_dir: Optional[Path] = None):
        """Initializes ExportManager.
        
        Args:
            output_dir: Path to directory for saved export files.
        """
        self.output_dir = output_dir or Path("reports")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export_json(self, data: Dict[str, Any], filename: str = "analytics_export.json") -> Path:
        """Exports analytics data dictionary to JSON file."""
        target_path = self.output_dir / filename
        with open(target_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)
        logger.info(f"Exported analytics data to JSON: {target_path}")
        return target_path

    def export_csv(self, data: Dict[str, Any], filename: str = "analytics_export.csv") -> Path:
        """Exports flattened analytics key-value pairs to CSV file."""
        target_path = self.output_dir / filename
        rows = []

        def flatten(d: Dict[str, Any], prefix: str = ""):
            for k, v in d.items():
                key_name = f"{prefix}.{k}" if prefix else k
                if isinstance(v, dict):
                    flatten(v, key_name)
                elif isinstance(v, list):
                    rows.append({"Metric": key_name, "Value": json.dumps(v)})
                else:
                    rows.append({"Metric": key_name, "Value": str(v)})

        flatten(data)
        with open(target_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Metric", "Value"])
            writer.writeheader()
            writer.writerows(rows)

        logger.info(f"Exported analytics data to CSV: {target_path}")
        return target_path

    def export_excel(self, data: Dict[str, Any], filename: str = "analytics_export.xlsx") -> Path:
        """Exports analytics data to Excel workbook with multiple sheets."""
        target_path = self.output_dir / filename
        try:
            with pd.ExcelWriter(target_path, engine="openpyxl") as writer:
                for section_name, content in data.items():
                    if isinstance(content, dict):
                        df = pd.DataFrame(list(content.items()), columns=["Metric", "Value"])
                    elif isinstance(content, list):
                        df = pd.DataFrame(content)
                    else:
                        df = pd.DataFrame([{"Metric": section_name, "Value": str(content)}])
                    
                    sheet_title = str(section_name)[:30]  # Excel sheet limit is 31 chars
                    df.to_excel(writer, sheet_name=sheet_title, index=False)
        except (ImportError, ModuleNotFoundError):
            # Fallback to CSV format if openpyxl engine is missing
            fallback_path = target_path.with_suffix(".csv")
            return self.export_csv(data, fallback_path.name)

        logger.info(f"Exported analytics data to Excel: {target_path}")
        return target_path

    def export_markdown(self, markdown_text: str, filename: str = "analytics_export.md") -> Path:
        """Exports analytics markdown report to Markdown file."""
        target_path = self.output_dir / filename
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(markdown_text)
        logger.info(f"Exported analytics report to Markdown: {target_path}")
        return target_path

    def export_pdf(self, title: str, summary_data: Dict[str, Any], filename: str = "Platform_Report.pdf") -> Path:
        """Generates a styled PDF report using ReportLab."""
        target_path = self.output_dir / filename
        doc = SimpleDocTemplate(
            str(target_path),
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36,
        )

        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "TitleStyle",
            parent=styles["Heading1"],
            fontSize=22,
            textColor=colors.HexColor("#E50914"),
            spaceAfter=12,
        )
        heading_style = ParagraphStyle(
            "HeadingStyle",
            parent=styles["Heading2"],
            fontSize=14,
            textColor=colors.HexColor("#221F1F"),
            spaceBefore=10,
            spaceAfter=6,
        )
        body_style = styles["Normal"]

        story = [
            Paragraph(f"CineVerse BI Analytics Report - {title}", title_style),
            Spacer(1, 10),
        ]

        for category, metrics in summary_data.items():
            if isinstance(metrics, dict):
                story.append(Paragraph(category.capitalize() + " Metrics", heading_style))
                table_data = [["Metric", "Value"]]
                for k, v in list(metrics.items())[:15]:  # limit rows for neatness
                    table_data.append([str(k).replace("_", " ").title(), str(v)])
                
                t = Table(table_data, colWidths=[250, 250])
                t.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E50914")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                    ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
                ]))
                story.append(t)
                story.append(Spacer(1, 12))

        doc.build(story)
        logger.info(f"Exported analytics report to PDF: {target_path}")
        return target_path
