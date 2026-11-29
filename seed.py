"""Datos de demostración:  python seed.py"""
from app import create_app
from app.extensions import db
from app.models import Company, User, Client, Device, SparePart, ServiceOrder, StatusHistory
from app import services as sv

app = create_app()


def user(company, name, email, role, pw="demo12345"):
    u = User(company_id=company.id if company else None, name=name, email=email, role=role)
    u.set_password(pw)
    db.session.add(u)
    return u


with app.app_context():
    if User.query.filter_by(email="super@plataforma.local").first():
        print("Ya existen datos de demostración.")
        raise SystemExit
    user(None, "Superadmin", "super@plataforma.local", "superadmin", "super12345")
    c = Company(name="Taller Demo Móviles", city="Medellín", phone="3001112233", email="admin@demo.co")
    db.session.add(c)
    db.session.flush()
    admin = user(c, "Ana Admin", "admin@demo.co", "admin")
    tech = user(c, "Tomás Técnico", "tecnico@demo.co", "tecnico")
    user(c, "Rita Recepción", "recepcion@demo.co", "recepcionista")
    db.session.flush()

    cl = [Client(company_id=c.id, name=n, phone=p, email=e) for n, p, e in [
        ("Laura Gómez", "3105550001", "laura@example.com"), ("Carlos Pérez", "3115550002", "carlos@example.com")]]
    db.session.add_all(cl)
    db.session.flush()
    devs = [Device(company_id=c.id, client_id=cl[0].id, brand="Samsung", model="Galaxy A54", color="Negro", imei="356789012345678"),
            Device(company_id=c.id, client_id=cl[1].id, brand="Apple", model="iPhone 11", color="Blanco")]
    db.session.add_all(devs)
    parts = [SparePart(company_id=c.id, sku="PAN-A54", name="Pantalla Galaxy A54", category="Pantalla", compatibility="Galaxy A54", cost=180000, price=260000, min_stock=1),
             SparePart(company_id=c.id, sku="BAT-I11", name="Batería iPhone 11", category="Batería", compatibility="iPhone 11", cost=45000, price=90000, min_stock=2)]
    db.session.add_all(parts)
    db.session.flush()
    sv.move(parts[0], "entrada", 3, admin, note="Stock inicial")
    sv.move(parts[1], "entrada", 2, admin, note="Stock inicial")

    for i, (cli, dev) in enumerate(zip(cl, devs), 1):
        o = ServiceOrder(company_id=c.id, code=f"OS-{i:05d}", client_id=cli.id, device_id=dev.id, technician_id=tech.id,
                         created_by_id=admin.id, reason="Revisión", reported_damage="No enciende" if i == 1 else "Batería dura poco",
                         accessories="Cargador", status="recibido")
        db.session.add(o)
        db.session.flush()
        db.session.add(StatusHistory(order_id=o.id, new_status="recibido", user_id=admin.id, note="Equipo recibido."))
        sv.notify(o, f"{o.code}: {sv.STATUS_EMAIL['recibido']}", f"Recibimos tu {dev.label}.")
    db.session.commit()
    print("Listo.\n  Superadmin: super@plataforma.local / super12345\n  Admin:      admin@demo.co / demo12345\n"
          "  Técnico:    tecnico@demo.co / demo12345\n  Recepción:  recepcion@demo.co / demo12345")
