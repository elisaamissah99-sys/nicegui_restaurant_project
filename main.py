from nicegui import ui, app
from sections import hero
from sections import welcome

# Expose the assets folder
app.add_static_files("/assets", "assets")

 # Add FontAwesome 
ui.add_head_html('''
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" integrity="" crossorigin="anonymous" referrerpolicy="no-referrer" />
                 <link rel="stylesheet" href="/assets/reset.css" />
    ''')



hero.render()
welcome.render()







ui.run()

