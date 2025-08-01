# Flask Library System

## Features
- User login (username/password or NRIC barcode)
- Book catalog + reservation with branch selection
- Loan period rules and return process
- Fine enforcement and payment simulation
- Admin dashboard
- Docker + Kubernetes ready

## Local Setup

1. Clone 
2. Run with Docker:
   ```
   docker-compose up --build
   ```
3. Visit 

## Kubernetes Setup
1. Build and push Docker image to your registry
2. Apply manifests:
   ```
   kubectl apply -f configmap.yaml
   kubectl apply -f secret.yaml
   kubectl apply -f deployment.yaml
   kubectl apply -f service.yaml
   ```

## Default Logins
- admin / admin123
- user1 / password123

## Notes
- System auto-cancels reservations not collected within 5 days
- Fines are $0.15/day per overdue book
