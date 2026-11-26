#!/bin/bash

echo "================================"
echo "SERVER HEALTH CHECK"
echo "================================"

echo ""
echo "Hostname:"
hostname

echo ""
echo "Uptime:"
uptime

echo ""
echo "CPU Cores:"
nproc

echo ""
echo "Memory Usage:"
free -h

echo ""
echo "Disk Usage:"
df -h /

echo ""
echo "Health Check Completed"
echo "================================"
