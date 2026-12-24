# -*- coding: utf-8 -*-
{
    "name": "Low Stock Scarcity Badges for Odoo | Stock Urgency Alerts in Shop & Cart",
    "version": "16.0.1.0.0",
    "summary": "Show a configurable low stock badge on the Odoo product page, shop grid and cart when a variant's sellable quantity reaches your threshold.",
    "author": "ModForge",
    "images": ["static/description/cover.png",
               "static/description/screenshot_1.png",
               "static/description/screenshot_2.png"],
    "license": "OPL-1",
    "category": "Website/Website",
    "depends": ["website_sale", "website_sale_stock"],
    "data": [
        "views/product_views.xml",
        "views/website_views.xml",
        "views/templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "bs_low_stock_urgency/static/src/css/low_stock.css",
        ],
    },
    "installable": True,
    "application": False,
    "price": 19.0,
    "currency": "USD",
}
