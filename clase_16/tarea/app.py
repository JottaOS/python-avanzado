from database.config import Base, engine
from flask import Flask
from routes.routes import routes
from routes.ticket_routes import ticket_routes

app = Flask(__name__)
app.register_blueprint(routes)
app.register_blueprint(ticket_routes)

if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    app.run(debug=True)
