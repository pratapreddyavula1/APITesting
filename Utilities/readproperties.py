import os
import configparser

# Build config path dynamically
config_path = os.path.join(os.getcwd(), "Configurations", "config.ini")

config = configparser.ConfigParser()
config.read(config_path)

def baseurl():
    return config.get("API", "base_url")

def headers():
    return config.get("API", "headers")

def get_productid():
    return config.get("DATA", "product_id")

def set_productid(value):
    config.set("DATA", "product_id", str(value))
    with open(config_path, "w") as f:
        config.write(f)
def get_userid():
    return config.get("DATA", "user_id")

def set_userid(value):
    config.set("DATA", "user_id", str(value))
    with open(config_path, "w") as f:
        config.write(f)