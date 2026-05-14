from decimal import Decimal, InvalidOperation

from flask import Flask, Response, flash, redirect, render_template, request, url_for

from config import Config
from models import Product, db
from services.xml_service import build_inventory_report


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


@app.template_filter("currency")
def currency_filter(value):
    return f"${float(value):,.2f}"


def seed_demo_data():
    if Product.query.count() > 0:
        return

    demo_products = [
        Product(
            name="Laptop Empresarial",
            category="Tecnologia",
            price=Decimal("850.00"),
            stock=4,
            description="Equipo para oficinas y trabajo remoto.",
        ),
        Product(
            name="Silla Ergonomica",
            category="Oficina",
            price=Decimal("190.00"),
            stock=8,
            description="Silla ajustable con soporte lumbar.",
        ),
        Product(
            name="Mouse Inalambrico",
            category="Tecnologia",
            price=Decimal("25.50"),
            stock=18,
            description="Periferico de uso diario con conexion USB.",
        ),
        Product(
            name="Cuaderno Ejecutivo",
            category="Papeleria",
            price=Decimal("7.99"),
            stock=3,
            description="Cuaderno de 100 hojas para notas de reuniones.",
        ),
    ]
    db.session.add_all(demo_products)
    db.session.commit()


def parse_product_form(form_data):
    name = form_data.get("name", "").strip()
    category = form_data.get("category", "").strip()
    description = form_data.get("description", "").strip()
    errors = []

    try:
        price = Decimal(form_data.get("price", "0").strip())
        if price < 0:
            raise InvalidOperation
    except (InvalidOperation, AttributeError):
        errors.append("El precio debe ser un numero valido mayor o igual a cero.")
        price = Decimal("0")

    try:
        stock = int(form_data.get("stock", "0").strip())
        if stock < 0:
            raise ValueError
    except (ValueError, AttributeError):
        errors.append("El stock debe ser un numero entero mayor o igual a cero.")
        stock = 0

    if not name:
        errors.append("El nombre es obligatorio.")

    if not category:
        errors.append("La categoria es obligatoria.")

    return {
        "name": name,
        "category": category,
        "price": price,
        "stock": stock,
        "description": description,
        "errors": errors,
    }


with app.app_context():
    db.create_all()
    seed_demo_data()


@app.get("/")
def index():
    products = Product.query.order_by(Product.category.asc(), Product.name.asc()).all()
    selected_product = None
    edit_id = request.args.get("edit", type=int)

    if edit_id:
        selected_product = db.get_or_404(Product, edit_id)

    categories = sorted({product.category for product in products})
    total_inventory_value = sum(float(product.inventory_value) for product in products)
    low_stock_count = sum(
        1 for product in products if product.stock <= app.config["LOW_STOCK_THRESHOLD"]
    )

    return render_template(
        "index.html",
        products=products,
        categories=categories,
        selected_product=selected_product,
        low_stock_threshold=app.config["LOW_STOCK_THRESHOLD"],
        total_inventory_value=total_inventory_value,
        low_stock_count=low_stock_count,
    )


@app.post("/productos")
def create_product():
    payload = parse_product_form(request.form)

    if payload["errors"]:
        for error in payload["errors"]:
            flash(error, "error")
        return redirect(url_for("index"))

    product = Product(
        name=payload["name"],
        category=payload["category"],
        price=payload["price"],
        stock=payload["stock"],
        description=payload["description"],
    )
    db.session.add(product)
    db.session.commit()
    flash("Producto registrado correctamente.", "success")
    return redirect(url_for("index"))


@app.post("/productos/<int:product_id>/actualizar")
def update_product(product_id):
    product = db.get_or_404(Product, product_id)
    payload = parse_product_form(request.form)

    if payload["errors"]:
        for error in payload["errors"]:
            flash(error, "error")
        return redirect(url_for("index", edit=product_id))

    product.name = payload["name"]
    product.category = payload["category"]
    product.price = payload["price"]
    product.stock = payload["stock"]
    product.description = payload["description"]
    db.session.commit()
    flash("Producto actualizado correctamente.", "success")
    return redirect(url_for("index"))


@app.post("/productos/<int:product_id>/eliminar")
def delete_product(product_id):
    product = db.get_or_404(Product, product_id)
    db.session.delete(product)
    db.session.commit()
    flash(f"Se elimino el producto '{product.name}'.", "success")
    return redirect(url_for("index"))


@app.get("/reportes")
def reports():
    products = Product.query.order_by(Product.category.asc(), Product.name.asc()).all()
    report = build_inventory_report(products)
    low_stock_products = [
        product
        for product in products
        if product.stock <= app.config["LOW_STOCK_THRESHOLD"]
    ]

    return render_template(
        "reportes.html",
        xml_string=report["xml_string"],
        total_value=report["total_value"],
        category_breakdown=report["category_breakdown"],
        product_count=report["product_count"],
        low_stock_products=low_stock_products,
    )


@app.get("/reportes/xml")
def download_xml():
    products = Product.query.order_by(Product.category.asc(), Product.name.asc()).all()
    report = build_inventory_report(products)
    return Response(report["xml_string"], mimetype="application/xml")


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
