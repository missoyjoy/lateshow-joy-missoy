# LateShow Podcast API

This is a Flask RESTful API for managing podcast episodes, guests, and their appearances on the LateShow. It allows you to view episodes, guests, and add guest appearances with ratings.



## Technologies

- Python 3.12
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLite (default)
- sqlalchemy-serializer

---
## Installation & Setup
1. Clone the Repository
bash
git clone https://github.com/kevinkiplangat432/phase-4-week-1-code-challenge.git

cd superheroes-api
2. Create Virtual Environment
bash
### Create virtual environment
pipenv install

### Activate virtual environment
pipenv shell

3. Install Dependencies


4. Initialize Database
bash
### Seed the database with initial data
python seed.py

5. Run the Application
bash
### Development server
python app.py

### The API will be available at: http://localhost:5555

Testing the API

## Deployment
Local Deployment
Follow installation steps above

Run: python run.py

Access at: http://localhost:5555

Production Deployment (Example with Gunicorn)
bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 run:app
Environment Variables
Create a .env file in the root directory:

env
DATABASE_URL=sqlite:///podcast.db
FLASK_APP=app
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
Troubleshooting
Common Issues
"No such table" error


## Contributing
Fork the repository

Create a feature branch

Commit your changes

Push to the branch

Open a Pull Request

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments
Flask documentation and community

SQLAlchemy ORM

All contributors and testers

## Support
For support, please:

Check the troubleshooting section above

Review the API documentation

Create an issue in the GitHub repository

## Contact
Project Maintainer: Kevin kiplangat
Email: kiplangatkevin335@gmail.com
GitHub: https://github.com/kevinkiplangat432