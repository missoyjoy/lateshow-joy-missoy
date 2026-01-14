from app import app, db
from models import Episode, Guest, Appearance

with app.app_context():
    db.session.query(Appearance).delete()
    db.session.query(Episode).delete()
    db.session.query(Guest).delete()
    db.session.commit()

    ep1 = Episode(id=1, date="1/11/99", number=1)
    ep2 = Episode(id=2, date="1/12/99", number=2)

    db.session.add_all([ep1, ep2])
    db.session.commit()

    guest1 = Guest(id=1, name="Michael J. Fox", occupation="actor")
    guest2 = Guest(id=2, name="Sandra Bernhard", occupation="Comedian")
    guest3 = Guest(id=3, name="Tracey Ullman", occupation="television actress")

    db.session.add_all([guest1, guest2, guest3])
    db.session.commit()

    app1 = Appearance(id=1, rating=4, episode_id=1, guest_id=1)
    app2 = Appearance(id=2, rating=5, episode_id=2, guest_id=3)

    db.session.add_all([app1, app2])
    db.session.commit()
