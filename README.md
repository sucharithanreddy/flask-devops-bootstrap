# Running Flask App in Docker

This is a simple python Flask Applicaton that runs inside a docker container.

# How to run

Build the Docker Image 
   docker build -t flask-devops-app .
   
Run the container:
   docker run -p 5000:5000 flask-devops-app

Open in browser:
   http://localhost:5000

Health Check:
  http://localhost:5000/health


Expected Output:

http://127.0.0.1:5000/

{
  "description": "This is a simple Flask service running inside a Docker container.",
  "message": "Flask DevOps Bootstrap: Containerized Flask App",
  "status": "success"
}

http://127.0.0.1:5000/health

{
  "service": "flask-devops-bootstrap",
  "status": "healthy"
}

