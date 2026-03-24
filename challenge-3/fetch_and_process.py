"""
============================================================================
GAPBLUE WEEK 1 ASSESSMENT — CHALLENGE 3: Data Processor (Python component)
============================================================================

This script is called by run_pipeline.sh after data is fetched from the API.
It reads the raw JSON files, cross-references them, and generates reports.

REQUIREMENTS:
1. Read posts.json, users.json, and comments.json from the raw data directory
2. Cross-reference the data:
   - Enrich each post with the author's name and email (from users)
   - Count comments per post
   - Calculate average comments per user
3. Generate two output files:
   - report.json: Structured analysis results
   - report.txt: Human-readable summary

USAGE (called by run_pipeline.sh):
    python fetch_and_process.py --input-dir ./output/raw --output-dir ./output

============================================================================
"""

import argparse
import json
import os
from datetime import datetime
from typing import Any


class APIDataProcessor:
    """Processes and cross-references data fetched from JSONPlaceholder API."""

    def __init__(self, input_dir: str):
        """
        Initialize by loading all JSON files from the input directory.
        
        Args:
            input_dir: Path to directory containing posts.json, users.json, comments.json
        """
        self.input_dir = input_dir
        # TODO: Load all three JSON files
        # self.posts = self._load("posts.json")
        # self.users = self._load("users.json")
        # self.comments = self._load("comments.json")
        # TODO: Create lookup dicts for efficient cross-referencing
        # self.user_lookup = {u["id"]: u for u in self.users}
        raise NotImplementedError("Implement __init__")

    def _load(self, filename: str) -> list[dict]:
        """Load a JSON file from the input directory."""
        # TODO: Implement file loading with error handling
        raise NotImplementedError("Implement _load()")

    def enrich_posts(self) -> list[dict]:
        """
        Enrich each post with author info and comment count.
        
        Returns:
            List of dicts, each containing:
            - id, title, body (from post)
            - author_name, author_email (from users, matched by userId)
            - comment_count (count of comments where postId matches)
            
            Sorted by comment_count (descending)
        """
        # TODO: Implement post enrichment
        raise NotImplementedError("Implement enrich_posts()")

    def user_activity_summary(self) -> list[dict]:
        """
        Summarize activity per user.
        
        Returns:
            List of dicts, each containing:
            - user_id: int
            - name: str
            - email: str
            - city: str (from user's address)
            - post_count: int
            - total_comments_received: int (on their posts)
            - avg_comments_per_post: float (rounded to 1 decimal)
            
            Sorted by post_count (descending)
        """
        # TODO: Implement user activity summary
        raise NotImplementedError("Implement user_activity_summary()")

    def top_posts(self, n: int = 5) -> list[dict]:
        """
        Return the top N most-commented posts.
        
        Args:
            n: Number of top posts to return
            
        Returns:
            List of enriched post dicts (from enrich_posts), limited to top N
        """
        # TODO: Implement top posts
        raise NotImplementedError("Implement top_posts()")

    def generate_report(self, output_dir: str) -> None:
        """
        Generate both JSON and text reports.
        
        JSON report (report.json) should contain:
        {
            "generated_at": "ISO timestamp",
            "data_summary": {
                "total_posts": int,
                "total_users": int,
                "total_comments": int,
                "avg_comments_per_post": float
            },
            "top_posts": [...],
            "user_activity": [...]
        }
        
        Text report (report.txt) should be human-readable with:
        - Header with timestamp
        - Data summary section
        - Top 5 posts table
        - User activity table
        - Footer
        """
        # TODO: Implement report generation
        raise NotImplementedError("Implement generate_report()")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process API data and generate reports")
    parser.add_argument("--input-dir", required=True, help="Directory with raw JSON files")
    parser.add_argument("--output-dir", required=True, help="Directory for output reports")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    processor = APIDataProcessor(args.input_dir)
    processor.generate_report(args.output_dir)

    print(f"Reports generated in {args.output_dir}/")
