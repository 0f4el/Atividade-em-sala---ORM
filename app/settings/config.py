import configparser
import os

config = configparser.ConfigParser()
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
config.read(os.path.join(BASE_DIR, 'settings', 'config.ini'))

class Config:
    SQLALCHEMY_DATABASE_URI = config['database']['url']  # SQLAlchemy lê do config.ini
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = config['app'].getboolean('debug')
    HOST = config['app']['host']
    PORT = config['app'].getint('port')