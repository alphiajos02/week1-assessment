#!/bin/bash

file=""
output="report.txt"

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
        *)
            shift
            ;;
    esac
done

echo "File: $file"
total=$(wc -l < "$file")
unique_ips=$(awk '{print $1}' "$file" | sort -u | wc -l)

echo "Total: $total"
echo "Unique IPs: $unique_ips"
echo ""
echo "Top IPs:"
awk '{print $1}' "$file" | sort | uniq -c | sort -rn | head -5
