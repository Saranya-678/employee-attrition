# Employee Attrition Prediction System

AI-powered HR analytics platform using Django REST Framework + React + scikit-learn.

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Fill in your values
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm start                       # Runs on http://localhost:3002
```

### ML Model
The trained model is at `backend/ml/attrition_model.pkl`.
To retrain:
```bash
cd backend/ml
python train_model.py
```

## Environment Variables (backend/.env)
| Variable | Description |
|---|---|
| `SECRET_KEY` | Django secret key (generate a new one) |
| `DEBUG` | `True` for development, `False` for production |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hostnames |
| `EMAIL_HOST_USER` | Gmail address for sending alerts |
| `EMAIL_HOST_PASSWORD` | Gmail App Password (not your account password) |
| `CELERY_BROKER_URL` | Redis URL for async tasks |

## Architecture
- **Backend**: Django 4.2 + DRF + JWT authentication
- **Frontend**: React 18 with shared Axios instance
- **ML**: Gradient Boosting Classifier (5 features)
- **Database**: SQLite (dev) → PostgreSQL (production)

## API Authentication
All endpoints require a JWT Bearer token except `/api/users/login/` and `/api/users/register/`.

HR-only endpoints additionally require the user's `role` claim to be `HR`.

## Production Deployment
```bash
pip install gunicorn
python manage.py collectstatic --noinput
gunicorn backend.wsgi:application --workers 3 --bind 0.0.0.0:8000
```
