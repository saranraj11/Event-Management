# JKR Events — Event Management Web App

## Tech Stack
- **Backend**: Python Flask
- **Database**: SQLite (events.db)
- **Frontend**: HTML5, CSS3 (custom), Vanilla JavaScript

## Setup & Run

```bash
# 1. Install Flask
pip install flask

# 2. Navigate to folder
cd eventapp

# 3. Run the app
python app.py
```

Visit: http://localhost:5000

## Pages
| Route | Description |
|-------|-------------|
| / | Home page |
| /services | Catering, Photography, DJ services |
| /menu | South Indian Veg & Non-Veg menus |
| /Event photo gallery with filters |
| /about | About the company |
| /book | Booking form |
| /contact | Contact form |
| /admin/login | Admin login |
| /admin/dashboard | Admin dashboard |

## Admin Credentials
- **Username**: admin
- **Password**: admin123

## Features
- Fully responsive design (mobile + desktop)
- Booking form saves to SQLite database
- Admin can view/update/delete bookings
- Contact messages stored in database
- Gallery filter by event type
- Menu tabs (Veg / Non-Veg)
- Flash message notifications
- Scroll animations
