## Environment Variables

Create a `.env` file in the project root with:

SECRET_KEY=your-secret-key 
DEBUG=True 
DATABASE_NAME=moviehub_db 
DATABASE_USER=your_db_user 
DATABASE_PASSWORD=your_db_password 
DATABASE_HOST=localhost 
DATABASE_PORT=5432

## How to Change Your Django SECRET_KEY Safely
1. Generate a New Secret Key
The key needs to be long, random, and secure. Django doesn’t provide a command for this out of the box, but you can generate one using Python.

Here’s a simple script:

from django.core.management.utils import get_random_secret_key

print(get_random_secret_key())
To run this:

Open your terminal

Run the Django shell with python manage.py shell

Paste in the script

It’ll return something like:

x3%6kn$mlg58+as!rcvnmvd8%(2p!p#&yk@r)+tdlj*w9kx!5gx

Copy and paste this into your .env file as SECRET_KEY=