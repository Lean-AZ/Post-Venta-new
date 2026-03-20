# basic_inventory/__manifest__.py
{
    "name": "Basic Inventory",
    "version": "1.0",
    "category": "Inventory",
    "summary": "Módulo básico de inventario",
    "description": "Este módulo permite gestionar productos y su stock de manera simple.",
    "author": "Leandro Abreu",
    "depends": ["base"],
    'data': [
    'views/product_views.xml',      
    'security/ir.model.access.csv', 
],

    "installable": True,
    "application": True,
}
