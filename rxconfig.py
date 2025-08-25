import reflex as rx

config = rx.Config(
    app_name="app_tdah",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)