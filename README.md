# Distributed Rate Limiting Service

## Overview

This project is a scalable rate limiting service built using FastAPI and Redis. It enforces request limits per user using a sliding window algorithm, ensuring fair usage and protecting backend systems from overload.

The system is designed with real-world backend principles, including concurrency handling, externalized state management, and high-throughput request processing.

---

## Features

* Per-user rate limiting (e.g., 5 requests per minute)
* Sliding window algorithm for accurate rate control
* Redis-backed storage for scalability across multiple instances
* Concurrent request handling
* Load testing via simulated client requests

---

## Architecture

Client → FastAPI Server → Redis

* FastAPI handles incoming requests
* Redis stores request timestamps using sorted sets
* Rate limiter logic enforces request thresholds

---

## Tech Stack

* Python
* FastAPI
* Redis
* Uvicorn

---

## How It Works

Each request:

1. Removes expired timestamps outside the time window
2. Counts current requests for the user
3. Allows or rejects the request based on the limit
4. Stores the new request timestamp in Redis

Redis Sorted Sets are used for efficient time-based queries.

---

## Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-url>
cd rate-limiter
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Start Redis

Using Docker:

```
docker run -d -p 6379:6379 redis
```

### 5. Run the server

```
uvicorn app:app --reload
```

---

## API Usage

### Endpoint

`POST /request`

### Request Body

```
{
  "user_id": "user1"
}
```

### Responses

* `{ "status": "allowed" }`
* `{ "status": "rate_limited" }`

---

## Load Testing

Run the simulation script:

```
python simulate_load.py
```

This sends concurrent requests to test system behavior under load.

---

## Future Improvements

* Distributed multi-instance deployment
* Metrics and monitoring (Prometheus/Grafana)
* Token bucket or leaky bucket algorithms
* Authentication and user-level policies

---

## Key Learnings

* Handling concurrency and race conditions
* Designing scalable backend systems
* Using Redis for shared state management
* Implementing real-world rate limiting strategies

---

## Author

Chidubem Ezenna
