from collections import defaultdict
from decimal import Decimal
from xml.dom import minidom
from xml.etree.ElementTree import Element, SubElement, tostring


def _decimal_to_text(value: Decimal) -> str:
    return f"{value:.2f}"


def build_inventory_report(products):
    total_value = Decimal("0")
    category_totals = defaultdict(lambda: Decimal("0"))

    root = Element("inventario")
    resumen_node = SubElement(root, "resumen")
    productos_node = SubElement(root, "productos")

    for product in products:
        product_value = product.inventory_value
        total_value += product_value
        category_totals[product.category] += product_value

        product_node = SubElement(productos_node, "producto", id=str(product.id))
        SubElement(product_node, "nombre").text = product.name
        SubElement(product_node, "categoria").text = product.category
        SubElement(product_node, "precio").text = _decimal_to_text(product.price)
        SubElement(product_node, "stock").text = str(product.stock)
        SubElement(product_node, "valorInventario").text = _decimal_to_text(product_value)
        SubElement(product_node, "descripcion").text = product.description or "Sin descripcion"

    SubElement(resumen_node, "cantidadProductos").text = str(len(products))
    SubElement(resumen_node, "valorTotal").text = _decimal_to_text(total_value)

    categorias_node = SubElement(root, "categorias")
    category_breakdown = []

    for category, category_total in sorted(
        category_totals.items(), key=lambda item: item[1], reverse=True
    ):
        percentage = float((category_total / total_value) * 100) if total_value else 0.0
        category_node = SubElement(categorias_node, "categoria", nombre=category)
        SubElement(category_node, "valor").text = _decimal_to_text(category_total)
        SubElement(category_node, "porcentaje").text = f"{percentage:.2f}"
        category_breakdown.append(
            {
                "name": category,
                "value": float(category_total),
                "percentage": percentage,
            }
        )

    rough_xml = tostring(root, encoding="utf-8")
    pretty_xml = minidom.parseString(rough_xml).toprettyxml(indent="  ")

    return {
        "xml_string": pretty_xml,
        "total_value": float(total_value),
        "category_breakdown": category_breakdown,
        "product_count": len(products),
    }
