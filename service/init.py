"""
Customer Accounts Service

Paths:
------
GET    /accounts       - Returns a list of all Accounts
POST   /accounts       - Creates a new Account
GET    /accounts/{id}  - Returns the Account with a given id number
PUT    /accounts/{id}  - Updates the Account with a given id number
DELETE /accounts/{id}  - Deletes the Account with a given id number
"""
from flask import Flask
from flask_talisman import Talisman
from flask_cors import CORS
from service.common import log_handlers

app = Flask(__name__)

# Security Headers with Talisman
talisman = Talisman(app)

# CORS Policies
CORS(app)

# Import the routes After the Flask app is created
from service import routes, models  # noqa: F401, E402

# Set up logging for production
log_handlers.init_logging(app, "gunicorn.error")

app.logger.info(70 * "*")
app.logger.info("  A C C O U N T S   S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")