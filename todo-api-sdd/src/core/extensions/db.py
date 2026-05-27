from tinydb import TinyDB


def register_db(app):
    if "db" not in app.config:
        app.config["db"] = TinyDB("sbs.json")
    return app.config["db"]