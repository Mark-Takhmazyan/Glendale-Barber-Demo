import os
from nicegui import ui
ui.dark_mode().enable()
ui.query('.nicegui-content').classes('items-center')
ui.label("Glendale Barber Shop Demo").classes('text-4xl font-bold text-white text-center mb-4')
services = {
    "Taper": (35, 'https://www.tapertrends.com/img/portrait-hero.webp'),
    "Beard Trim": (15, 'https://www.hudsonhawk.com/wp-content/uploads/2024/06/Portrait-of-man-having-his-beard-trimmed-scaled.jpg'),
    "Shave": (10, 'https://leafshave.com/cdn/shop/files/Branch-Catalog_Image-Web.jpg?v=1787570042'),
    "Full Head Shave": (15, 'https://encrypted-tbn2.gstatic.com/images?q=tbn:ANd9GcTeOUiB4QSkB2Z1sFYZlcOSZTnS19kB0vEkuCSkaUmvTsQPoAvjxICf1n4sS2E'),
    "Eyebrow Trim": (10, 'https://media.istockphoto.com/id/526651763/photo/man-getting-his-eyebrows-trimmed-at-barber-shop.jpg?s=612x612&w=0&k=20&c=iLfm6oFdQH_RLQLRCZNai5iHpIhjhUmpI2khW6acDRA='),
    "Mid-High Fade": (40, 'https://barbersgroom.com/wp-content/uploads/2026/11/low-mid-high-fade-featured.webp'),
}
for cut, (price, img) in services.items():
    with ui.card().classes('w-96 bg-gray-800 p-4'):
        with ui.row().classes('w-full justify-between items-center'):
            ui.image(img).classes('w-35 h-35 rounded-lg object-cover')
            ui.label(cut).classes('text-xl font-bold text-white')
            ui.label(f'${price}').classes('text-xl font-bold text-amber-400')

with ui.card().classes('w-96 bg-gray-800 p-6 mt-4'):
    ui.label('Book Your Cut').classes('text-2xl font-bold text-white')
    cut = ui.select(list(services.keys()), label='Choose Haircut').classes('w-full')
    name = ui.input('Your Name').classes('w-full')
    phone = ui.input('Phone Number').classes('w-full')

    def book():
        if cut.value and name.value and phone.value:
            ui.notify(f'Booked {cut.value} for {name.value}!', type='positive')
        else:
            ui.notify('Please fill out all fields.', type='warning')

    ui.button('Book Now', on_click=book).classes('w-full bg-amber-500 text-black font-bold mt-2')

ui.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)), title="Glendale Barber Shop Demo")