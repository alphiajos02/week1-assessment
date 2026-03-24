#!/bin/bash
# ============================================================================
# GAPBLUE WEEK 1 ASSESSMENT — CHALLENGE 3: Integration Pipeline
# ============================================================================
#
# OBJECTIVE:
# Build an end-to-end data pipeline that combines bash orchestration with
# Python processing. The pipeline fetches data from a REST API, processes it,
# and generates a consolidated report. This tests EVERYTHING from Week 1.
#
# PIPELINE FLOW:
# 1. [Bash] Read config.env, validate environment, set up directories
# 2. [Bash] Use curl to fetch data from JSONPlaceholder API endpoints
# 3. [Python] Process and cross-reference the fetched data
# 4. [Python] Generate a summary report (JSON + readable text)
# 5. [Bash] Log everything, handle errors, clean up
#
# REQUIREMENTS:
# - Read configuration from config.env (source it)
# - Fetch data from all endpoints listed in config.env using curl
# - Pass downloaded files to fetch_and_process.py for analysis
# - Implement retry logic for failed API calls (up to MAX_RETRIES)
# - Set up a Python virtual environment and install dependencies
# - Use trap for cleanup on exit
# - All output goes to OUTPUT_DIR, all logs to LOG_DIR
#
# SCORING:
#   - Config loading & validation     : 10 pts
#   - Directory setup & cleanup       : 10 pts
#   - API fetching with retry logic   : 20 pts
#   - Python integration (venv + run) : 20 pts
#   - Logging throughout              : 15 pts
#   - Error handling (trap, set -e)   : 15 pts
#   - Code quality & comments         : 10 pts
#                                TOTAL: 100 pts
# ============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# --- TODO: Implement the pipeline below ---

# Step 1: Load configuration from config.env
# Hint: source "$SCRIPT_DIR/config.env"
# Validate that required variables are set

# Step 2: Create output and log directories
# Set up timestamped log file in LOG_DIR
# Register cleanup with trap

# Step 3: Fetch data from each endpoint
# Loop through ENDPOINTS (comma-separated)
# Use curl with timeout and retry logic
# Save each response as JSON in OUTPUT_DIR/raw/

# Step 4: Set up Python virtual environment
# Create venv if it doesn't exist
# Install any required packages (json, csv are built-in)
# Activate venv

# Step 5: Run the Python processor
# Pass the raw data directory and output directory as arguments
# Capture exit code and log success/failure

# Step 6: Final summary
# Log total time taken, files processed, report location

echo "TODO: Implement the integration pipeline"
echo "See the comments above for step-by-step guidance"
exit 1
