from app import create_app, db

app = create_app()

with app.app_context():
    print("Creando tablas relacionadas al módulo de capacitación...")
    db.create_all()
    print("Tablas verificadas/creadas exitosamente.")
