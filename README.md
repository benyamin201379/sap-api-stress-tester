# A Python-based tool for testing API performance under parallel load, measuring response times and success rates.

## Overview
Simple tool to test API performance under load using parallel requests.

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Stress Test Client] -->|parallel HTTP requests| B[FastAPI Backend]
    B --> C[Prediction Logic]
    C --> B
    B -->|JSON response| A
```

### 🔍 How it works

- The stress test client sends multiple parallel requests to the API
- The FastAPI backend processes each request
- A simple rule-based logic classifies the input
- Response times and success rates are measured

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
