# SAP API Stress Tester

## Overview
Simple tool to test API performance under load using parallel requests.

## Features
- Sends 50 parallel requests
- Measures response time
- Calculates success rate

## Tech Stack
Python, FastAPI, Requests, ThreadPoolExecutor

## Run

pip install fastapi uvicorn requests  
uvicorn main:app --reload  
python3 stress_test.py  

## Example Output

Total Requests: 50  
Successful: 50  
Failed: 0  
Average Time: 0.006 sec  

## Why this matters
Demonstrates API testing, performance measurement, and backend engineering skills.