import reflex as rx

config = rx.Config(
    app_name="app_tdah",
    db_url="sqlite:///tdah_app.db",  # Base locale
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)