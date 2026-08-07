"""Chart generation engine using matplotlib for visual analytics reporting."""

import os
from pathlib import Path
from typing import Dict, List, Any, Optional, Union

import matplotlib
matplotlib.use("Agg")  # Non-interactive background renderer
import matplotlib.pyplot as plt
import numpy as np

from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class ChartGenerator:
    """Generates analytical charts (bar, line, pie, scatter, histogram, heatmap, trend) saved as PNG images."""

    def __init__(self, output_dir: Optional[Path] = None):
        """Initializes ChartGenerator instance with output directory.
        
        Args:
            output_dir: Path to directory for saving chart PNG files.
        """
        self.output_dir = output_dir or Path("reports/charts")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        # Apply dark/modern theme styling
        plt.style.use("ggplot")

    def generate_bar_chart(
        self,
        data: Dict[str, Union[int, float]],
        title: str,
        xlabel: str,
        ylabel: str,
        filename: str = "bar_chart.png",
        color: str = "#E50914",
    ) -> Path:
        """Generates and saves a bar chart.
        
        Args:
            data: Mapping of category names to numeric values.
            title: Chart title.
            xlabel: X-axis label.
            ylabel: Y-axis label.
            filename: Output image filename.
            color: Hex color string.
            
        Returns:
            Path object of saved image.
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        categories = list(data.keys())
        values = list(data.values())

        ax.bar(categories, values, color=color, alpha=0.85)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated bar chart: {target_path}")
        return target_path

    def generate_line_chart(
        self,
        data: Dict[str, Union[int, float]],
        title: str,
        xlabel: str,
        ylabel: str,
        filename: str = "line_chart.png",
        color: str = "#E50914",
    ) -> Path:
        """Generates and saves a line graph."""
        fig, ax = plt.subplots(figsize=(10, 6))
        x_vals = list(data.keys())
        y_vals = list(data.values())

        ax.plot(x_vals, y_vals, marker="o", color=color, linewidth=2.5, markersize=6)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated line chart: {target_path}")
        return target_path

    def generate_pie_chart(
        self,
        data: Dict[str, Union[int, float]],
        title: str,
        filename: str = "pie_chart.png",
    ) -> Path:
        """Generates and saves a pie chart."""
        fig, ax = plt.subplots(figsize=(8, 8))
        labels = list(data.keys())
        sizes = list(data.values())

        colors = ["#E50914", "#B81D24", "#221F1F", "#F5F5F1", "#E50914", "#8C1111", "#DB202C"]
        ax.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%",
            startangle=140,
            colors=colors[: len(labels)],
        )
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated pie chart: {target_path}")
        return target_path

    def generate_histogram(
        self,
        values: List[Union[int, float]],
        bins: int,
        title: str,
        xlabel: str,
        ylabel: str,
        filename: str = "histogram.png",
        color: str = "#E50914",
    ) -> Path:
        """Generates and saves a histogram chart."""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(values, bins=bins, color=color, edgecolor="black", alpha=0.8)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated histogram: {target_path}")
        return target_path

    def generate_scatter_plot(
        self,
        x_vals: List[Union[int, float]],
        y_vals: List[Union[int, float]],
        title: str,
        xlabel: str,
        ylabel: str,
        filename: str = "scatter_plot.png",
        color: str = "#E50914",
    ) -> Path:
        """Generates and saves a scatter plot graph."""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.scatter(x_vals, y_vals, color=color, alpha=0.7, edgecolors="none", s=50)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated scatter plot: {target_path}")
        return target_path

    def generate_heatmap(
        self,
        matrix: List[List[float]],
        row_labels: List[str],
        col_labels: List[str],
        title: str,
        filename: str = "heatmap.png",
    ) -> Path:
        """Generates and saves a heatmap matrix visualization."""
        fig, ax = plt.subplots(figsize=(10, 8))
        cax = ax.matshow(matrix, cmap="Reds")
        fig.colorbar(cax)

        ax.set_xticks(np.arange(len(col_labels)))
        ax.set_yticks(np.arange(len(row_labels)))
        ax.set_xticklabels(col_labels, rotation=45, ha="left")
        ax.set_yticklabels(row_labels)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
        plt.tight_layout()

        target_path = self.output_dir / filename
        fig.savefig(target_path, dpi=300)
        plt.close(fig)
        logger.info(f"Generated heatmap: {target_path}")
        return target_path

    def generate_all_dashboard_charts(self, analytics_summary: Dict[str, Any]) -> List[Path]:
        """Generates a complete suite of standard charts for the dashboard report."""
        generated = []
        try:
            # 1. Genre Distribution Bar Chart
            if "movie" in analytics_summary and "genre_distribution" in analytics_summary["movie"]:
                path = self.generate_bar_chart(
                    analytics_summary["movie"]["genre_distribution"],
                    "Movie Distribution by Genre",
                    "Genre",
                    "Movie Count",
                    "genre_distribution.png",
                )
                generated.append(path)

            # 2. Rating Star Histogram
            if "rating" in analytics_summary and "rating_distribution" in analytics_summary["rating"]:
                path = self.generate_bar_chart(
                    analytics_summary["rating"]["rating_distribution"],
                    "Rating Distribution (Stars)",
                    "Star Rating Score",
                    "Rating Count",
                    "rating_distribution.png",
                    color="#B81D24",
                )
                generated.append(path)

            # 3. Reviews Per Day Line Chart
            if "review" in analytics_summary and "reviews_per_day" in analytics_summary["review"]:
                path = self.generate_line_chart(
                    analytics_summary["review"]["reviews_per_day"],
                    "Reviews Published Per Day",
                    "Date",
                    "Review Count",
                    "reviews_per_day.png",
                )
                generated.append(path)

            # 4. User Country Demographics Pie Chart
            if "user" in analytics_summary and "top_countries" in analytics_summary["user"]:
                path = self.generate_pie_chart(
                    analytics_summary["user"]["top_countries"],
                    "Top User Countries Demographics",
                    "user_countries.png",
                )
                generated.append(path)

        except Exception as e:
            logger.error(f"Error generating dashboard charts: {e}")

        return generated
