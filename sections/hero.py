from nicegui import ui, app



def render():
    # Big container with hero background
    with ui.element("div").style(
        "background-image: url(/assets/hero.jpg); "
        "background-size: cover; "
        "background-position: center; "
        "background-repeat: no-repeat;"
    ).classes("h-screen w-screen flex flex-col justify-center items-center"):
        
        # Nav bar (fixed at top)
        with ui.element("nav").classes(
            "flex flex-row justify-between items-center w-full p-4 bg-white/70 fixed left-0 top-0 z-10"
        ):
            # Logo
            ui.label("Logo").classes("text-2xl font-bold")
            
            # Navigation links
            navlinks = [
                {"title": "Home", "path": "/"},
                {"title": "Menu", "path": "/"},
                {"title": "Reservation", "path": "/"},
                {"title": "Gallery", "path": "/"},
                {"title": "About", "path": "/"},
                {"title": "Blog", "path": "/"},
                {"title": "Contact", "path": "/"},
            ]
            
            with ui.row().classes("gap-6"):
                for item in navlinks:
                    ui.link(item["title"], item["path"]).classes(
                        "relative inline-block no-underline uppercase font-bold text-lg text-gray-800 hover:text-blue-500 "
                        "after:content-[''] after:absolute after:left-1/2 after:bottom-[-2px] after:h-[2px] after:w-0 after:bg-blue-500 "
                        "after:transition-all after:duration-300 after:-translate-x-1/2 hover:after:w-full"
                    )
            
            # Social icons (using FontAwesome)
            with ui.row().classes("gap-4"):
                ui.html('<i class="fab fa-facebook text-2xl"></i>')
                ui.html('<i class="fab fa-twitter text-2xl"></i>')
                ui.html('<i class="fab fa-instagram text-2xl"></i>')

        # Hero text content (centered in the background)
        with ui.element("div").classes("font-bold font-sans text-center mt-20"):  
            ui.label("Welcome to").classes("text-5xl drop-shadow-lg")
            ui.html("<h1>Casa D'Amor</h1>").classes("text-8xl text-red-800 drop-shadow-xl")
            ui.button("MENU", color="red-800").classes("mt-6 px-6 py-3 text-lg rounded-full shadow-lg")


ui.run()
