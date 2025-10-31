# Ambassador Demo

## Introduction

The **Ambassador Pattern** is a microservices design pattern where a helper service (the "ambassador") acts as a proxy between your application and external services. Instead of your application directly connecting to remote services, it communicates with a local ambassador that handles the complexity of routing, service discovery, and network communication.

This demo implements the Ambassador pattern using three Docker containers:
- **App** (Flask): The main application that needs to communicate with an external service
- **Ambassador** (Nginx): A sidecar proxy that intercepts and forwards requests
- **External Service** (Nginx): Simulates a remote service that the app needs to access

**Benefits:**
- **Decoupling**: The app doesn't need to know where the external service is located
- **Flexibility**: Change service endpoints without modifying application code
- **Simplified Testing**: Easy to mock or replace external dependencies
- **Additional Features**: The ambassador can add caching, retry logic, load balancing, or monitoring

## Run and Test the Demo
Step 1: Make sure Docker Desktop is running.

Step 2: In your terminal, from the ambassador-demo directory, run:
```bash
docker-compose up --build
```

Step 3: Wait for the logs to show that all services are running. You'll see output from all three containers.

Step 4: Open your web browser or use curl to access the main application:

```bash
curl http://localhost:5001
```