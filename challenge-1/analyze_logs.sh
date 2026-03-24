#!/bin/bash
set -euo pipefail

file=""
output="report.txt"
top_n=5
verbose=false

log_msg() {
    if [ "$verbose" = true ]; then
        echo "[INFO] $1"
    fi
}

usage() {
    echo "Usage: $0 --file <log_file> [--output <output_file>] [--top <n>] [--verbose]"
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --file)
            file="$2"
            shift 2
            ;;
        --output)
            output="$2"
            shift 2
            ;;
        --top)
            top_n="$2"
            shift 2
            ;;
        --verbose)
            verbose=true
            shift
            ;;
        *)
            echo "Unknown argument: $1"
            usage
            ;;
    esac
done

if [ -z "$file" ]; then
    echo "Error: file not provided"
    usage
fi

if [ ! -f "$file" ]; then
    echo "Error: file not found - $file"
    exit 1
fi

log_msg "Starting analysis on $file"

{
    total=$(wc -l < "$file")
    unique_ips=$(awk '{print $1}' "$file" | sort -u | wc -l)

    echo "===== Summary ====="
    echo "Total requests : $total"
    echo "Unique IPs     : $unique_ips"
    echo

    echo "===== Top $top_n IPs ====="
    awk '{print $1}' "$file" | sort | uniq -c | sort -rn | head -n "$top_n"
    echo

    echo "===== Status Codes ====="
    awk '{print $9}' "$file" | sort | uniq -c | sort -rn
    echo

    echo "===== HTTP Methods ====="
    awk '{print $6}' "$file" | tr -d '"' | sort | uniq -c | sort -rn
    echo

    echo "===== Error Analysis ====="
    awk '$9 >= 400 && $9 < 600 {print $1, $4, $5, $6, $7, $9}' "$file"
    echo

    echo "===== Bandwidth ====="
    total_bytes=$(awk '{sum += $10} END {print sum+0}' "$file")
    echo "Total bytes transferred: $total_bytes"
    echo "Top 5 largest responses:"
    awk '{print $10, $7}' "$file" | sort -rn | head -5
    echo

    echo "===== Security Check ====="
    suspicious=$(awk '($9==401 || $9==403) && $7 ~ /login/ {print $1}' "$file" | sort | uniq -c | awk '$1 >= 3')
    if [ -z "$suspicious" ]; then
        echo "No suspicious IPs found"
    else
        echo "$suspicious"
    fi
} | tee "$output"

log_msg "Report saved to $output"
