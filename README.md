# Scalable Backend Service Platform

## Features
- User Authentication (JWT-based)
- Secure Password Hashing
- Protected Routes
- MongoDB Atlas Integration
- Redis Caching for Performance Optimization

## Tech Stack
- FastAPI
- MongoDB
- Redis
- Python

## Architecture
Layered architecture:
Routes → Services → Database + Cache

##  How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
