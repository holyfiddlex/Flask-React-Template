# from templates import app
# #Load this config object for development mode
# app.config.from_object('configurations.DevelopmentConfig')
# app.run()
from apps import app

if __name__ == "__main__":
    app.run(debug=True)


