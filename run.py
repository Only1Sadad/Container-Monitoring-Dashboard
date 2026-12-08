"""
This script is responsible for starting a Flask application.
this creates an instance of the Flask application 
using the application factory pattern and 
runs it on the specified host and port.

"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9009)