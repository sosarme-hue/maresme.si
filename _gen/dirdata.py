# Directorio de negocios por municipio: lee _gen/dir/<slug>.txt
# Formato de cada línea: nombre|tipo|dirección|teléfono|web|nota|opiniones|lat|lon|cid
import os, re, unicodedata
GEN = os.path.dirname(os.path.abspath(__file__))

# tipo -> (sección, es, ca, en)
TYPES = {
 'Restaurant': ('comer', 'Restaurante', 'Restaurant', 'Restaurant'),
 'Mediterranean restaurant': ('comer', 'Cocina mediterránea', 'Cuina mediterrània', 'Mediterranean'),
 'Catalonian restaurant': ('comer', 'Cocina catalana', 'Cuina catalana', 'Catalan cuisine'),
 'Seafood restaurant': ('comer', 'Pescado y marisco', 'Peix i marisc', 'Seafood'),
 'Tapas bar': ('comer', 'Tapas', 'Tapes', 'Tapas'),
 'Wine bar': ('comer', 'Vinoteca y taberna', 'Vinoteca i taverna', 'Wine bar'),
 'Bar & grill': ('comer', 'Brasa', 'Brasa', 'Grill'),
 'Bar': ('comer', 'Bar', 'Bar', 'Bar'),
 'Pizza restaurant': ('comer', 'Pizzería', 'Pizzeria', 'Pizza'),
 'Italian restaurant': ('comer', 'Italiano', 'Italià', 'Italian'),
 'Korean restaurant': ('comer', 'Coreano y japonés', 'Coreà i japonès', 'Korean & Japanese'),
 'Sushi restaurant': ('comer', 'Sushi', 'Sushi', 'Sushi'),
 'Hamburger restaurant': ('comer', 'Hamburguesería', 'Hamburgueseria', 'Burgers'),
 'Argentinian restaurant': ('comer', 'Cocina argentina', 'Cuina argentina', 'Argentinian'),
 'Fine dining restaurant': ('comer', 'Alta cocina', 'Alta cuina', 'Fine dining'),
 'Mexican restaurant': ('comer', 'Mexicano', 'Mexicà', 'Mexican'),
 'Cafe': ('comer', 'Cafetería', 'Cafeteria', 'Café'),
 'Takeaway': ('comer', 'Comida para llevar', 'Menjar per emportar', 'Takeaway'),
 'Ice cream shop': ('comer', 'Heladería', 'Gelateria', 'Ice cream'),
 'Caterer': ('comer', 'Catering', 'Càtering', 'Caterer'),
 'Hotel': ('dormir', 'Hotel', 'Hotel', 'Hotel'),
 'Country house': ('dormir', 'Casa rural', 'Casa rural', 'Country house'),
 'Bakery': ('compras', 'Panadería', 'Fleca', 'Bakery'),
 'Pastry shop': ('compras', 'Pastelería', 'Pastisseria', 'Pastry shop'),
 'Butcher shop': ('compras', 'Carnicería y charcutería', 'Carnisseria i xarcuteria', 'Butcher & deli'),
 'Fish store': ('compras', 'Pescadería', 'Peixateria', 'Fishmonger'),
 'Greengrocer': ('compras', 'Frutería', 'Fruiteria', 'Greengrocer'),
 'Cheese shop': ('compras', 'Quesería', 'Formatgeria', 'Cheese shop'),
 'Gourmet grocery store': ('compras', 'Tienda gourmet', 'Botiga gourmet', 'Gourmet shop'),
 'Wine store': ('compras', 'Tienda de vinos', 'Botiga de vins', 'Wine shop'),
 'Winery': ('ocio', 'Bodega y enoturismo', 'Celler i enoturisme', 'Winery & wine tourism'),
 'Farm shop': ('compras', 'Producto de payés', 'Producte de pagès', 'Farm produce'),
 'Health food store': ('compras', 'Herbolario', 'Herbolari', 'Health food shop'),
 'Frozen food store': ('compras', 'Congelados', 'Congelats', 'Frozen food'),
 'Candy store': ('compras', 'Golosinas', 'Llaminadures', 'Sweet shop'),
 'Garden center': ('compras', 'Jardinería', 'Jardineria', 'Garden centre'),
 'Florist': ('compras', 'Floristería', 'Floristeria', 'Florist'),
 'Clothing store': ('compras', 'Moda', 'Moda', 'Fashion'),
 "Children's clothing store": ('compras', 'Moda infantil', 'Moda infantil', "Children's fashion"),
 'Baby store': ('compras', 'Bebés', 'Nadons', 'Baby shop'),
 'Toy store': ('compras', 'Juguetería', 'Botiga de joguines', 'Toy shop'),
 'Bookstore': ('compras', 'Librería', 'Llibreria', 'Bookshop'),
 'Jewelry store': ('compras', 'Joyería', 'Joieria', 'Jewellery'),
 'Hardware store': ('compras', 'Ferretería', 'Ferreteria', 'Hardware store'),
 'Home goods store': ('compras', 'Hogar', 'Llar', 'Homeware'),
 'Furniture store': ('compras', 'Muebles', 'Mobles', 'Furniture'),
 'Electronics store': ('compras', 'Electrónica y móviles', 'Electrònica i mòbils', 'Electronics'),
 'Computer store': ('compras', 'Informática', 'Informàtica', 'Computers'),
 'Bicycle store': ('compras', 'Tienda de bicis', 'Botiga de bicis', 'Bike shop'),
 'Optician': ('compras', 'Óptica', 'Òptica', 'Optician'),
 'Pet supply store': ('compras', 'Tienda de mascotas', 'Botiga d’animals', 'Pet shop'),
 'Auto parts store': ('compras', 'Recambios', 'Recanvis', 'Car parts'),
 'Shop': ('compras', 'Tienda', 'Botiga', 'Shop'),
 'Pharmacy': ('servicios', 'Farmacia', 'Farmàcia', 'Pharmacy'),
 'Dentist': ('servicios', 'Dentista', 'Dentista', 'Dentist'),
 'Physical therapist': ('servicios', 'Fisioterapia', 'Fisioteràpia', 'Physiotherapy'),
 'Veterinarian': ('servicios', 'Veterinario', 'Veterinari', 'Vet'),
 'Pet groomer': ('servicios', 'Peluquería canina', 'Perruqueria canina', 'Pet grooming'),
 'Pet services': ('servicios', 'Guardería canina', 'Guarderia canina', 'Dog day care'),
 'Hair salon': ('servicios', 'Peluquería', 'Perruqueria', 'Hair salon'),
 'Barber shop': ('servicios', 'Barbería', 'Barberia', 'Barber'),
 'Beauty salon': ('servicios', 'Estética', 'Estètica', 'Beauty salon'),
 'Nail salon': ('servicios', 'Manicura', 'Manicura', 'Nail salon'),
 'Spa': ('servicios', 'Spa y masajes', 'Spa i massatges', 'Spa & massage'),
 'Real estate agency': ('servicios', 'Inmobiliaria', 'Immobiliària', 'Estate agent'),
 'Auto repair shop': ('servicios', 'Taller mecánico', 'Taller mecànic', 'Car repairs'),
 'Motorcycle repair shop': ('servicios', 'Taller de motos', 'Taller de motos', 'Motorbike repairs'),
 'Car wash': ('servicios', 'Lavado de coches', 'Rentat de cotxes', 'Car wash'),
 'Taxi service': ('servicios', 'Taxi', 'Taxi', 'Taxi'),
 'Photographer': ('servicios', 'Fotógrafo', 'Fotògraf', 'Photographer'),
 'Home services': ('servicios', 'Reformas y hogar', 'Reformes i llar', 'Home improvements'),
 'Locksmith': ('servicios', 'Cerrajería y metal', 'Serralleria i metall', 'Locksmith & metalwork'),
 'Travel agency': ('servicios', 'Agencia de viajes', 'Agència de viatges', 'Travel agency'),
 'Tourist information center': ('servicios', 'Oficina de turismo', 'Oficina de turisme', 'Tourist office'),
 'Wedding venue': ('ocio', 'Bodas y eventos', 'Casaments i esdeveniments', 'Weddings & events'),
 'Event venue': ('ocio', 'Bodas y eventos', 'Casaments i esdeveniments', 'Weddings & events'),
 'Sports club': ('ocio', 'Club deportivo', 'Club esportiu', 'Sports club'),
 'Gym': ('ocio', 'Gimnasio', 'Gimnàs', 'Gym'),
 'Yoga studio': ('ocio', 'Yoga', 'Ioga', 'Yoga'),
 'Dance school': ('ocio', 'Escuela de baile', 'Escola de ball', 'Dance school'),
 'Escape room center': ('ocio', 'Escape room', 'Escape room', 'Escape room'),
 'Marina': ('ocio', 'Puerto y club náutico', 'Port i club nàutic', 'Marina & yacht club'),
 'Golf course': ('ocio', 'Golf', 'Golf', 'Golf'),
 'Tennis club': ('ocio', 'Club de tenis y pádel', 'Club de tennis i pàdel', 'Tennis & padel club'),
 'Water sports': ('ocio', 'Deportes náuticos', 'Esports nàutics', 'Water sports'),
 'Galician restaurant': ('comer', 'Gallego', 'Gallec', 'Galician'),
 'Sailing school': ('ocio', 'Escuela de vela', 'Escola de vela', 'Sailing school'),
 'British restaurant': ('comer', 'Pub británico', 'Pub britànic', 'British pub'),
 'Venezuelan restaurant': ('comer', 'Venezolano', 'Veneçolà', 'Venezuelan'),
 'Massage therapist': ('servicios', 'Masajes', 'Massatges', 'Massage'),
 'Beauty supply store': ('compras', 'Cosmética', 'Cosmètica', 'Beauty supplies'),
 'Driving school': ('servicios', 'Autoescuela', 'Autoescola', 'Driving school'),
 'Castilian restaurant': ('comer', 'Asador castellano', 'Rostidor castellà', 'Castilian grill'),
 'Vegan restaurant': ('comer', 'Vegano', 'Vegà', 'Vegan'),
 'Thai restaurant': ('comer', 'Tailandés', 'Tailandès', 'Thai'),
 'Vegetarian restaurant': ('comer', 'Vegetariano', 'Vegetarià', 'Vegetarian'),
 'Hobby store': ('compras', 'Cómics y juegos', 'Còmics i jocs', 'Games & collectibles'),
 'Cinema': ('ocio', 'Cine', 'Cinema', 'Cinema'),
 'Creperie': ('comer', 'Crepería', 'Creperia', 'Crêperie'),
 'Japanese restaurant': ('comer', 'Japonés', 'Japonès', 'Japanese'),
 'Farm tour': ('ocio', 'Visita a granja', 'Visita a granja', 'Farm visit'),
 'Picnic ground': ('ocio', 'Zona de barbacoas', 'Zona de barbacoes', 'Barbecue area'),
 'Camping store': ('compras', 'Tienda de camping', 'Botiga de càmping', 'Camping store'),
 'Bridal shop': ('compras', 'Novias', 'Núvies', 'Bridal shop'),
 'Gift shop': ('compras', 'Regalos', 'Regals', 'Gift shop'),
 'Tattoo shop': ('servicios', 'Tatuajes', 'Tatuatges', 'Tattoo studio'),
 'Market': ('compras', 'Mercado', 'Mercat', 'Market'),
 'Beach': ('ocio', 'Playa', 'Platja', 'Beach'),
 'Park': ('ocio', 'Parque', 'Parc', 'Park'),
 'Campground': ('dormir', 'Camping', 'Càmping', 'Campsite'),
 'Holiday apartment rental': ('dormir', 'Apartamentos turísticos', 'Apartaments turístics', 'Holiday apartments'),
 'Hostel': ('dormir', 'Albergue', 'Alberg', 'Hostel'),
 'Supermarket': ('compras', 'Supermercado', 'Supermercat', 'Supermarket'),
 'Shoe store': ('compras', 'Zapatería', 'Sabateria', 'Shoe shop'),
 'Sporting goods store': ('compras', 'Deportes', 'Esports', 'Sports shop'),
 'Cocktail bar': ('comer', 'Coctelería', 'Cocteleria', 'Cocktail bar'),
 'Chinese restaurant': ('comer', 'Restaurante chino', 'Restaurant xinès', 'Chinese'),
 'Indian restaurant': ('comer', 'Restaurante indio', 'Restaurant indi', 'Indian'),
 'Asian restaurant': ('comer', 'Cocina asiática', 'Cuina asiàtica', 'Asian'),
 'Brewery': ('comer', 'Cervecería', 'Cerveseria', 'Brewery'),
 'Amusement park': ('ocio', 'Parque de ocio', 'Parc de lleure', 'Leisure park'),
 'Bicycle rental': ('ocio', 'Alquiler de bicis', 'Lloguer de bicis', 'Bike hire'),
 'Tour operator': ('ocio', 'Actividades y excursiones', 'Activitats i excursions', 'Tours & activities'),
 'Church': ('ocio', 'Iglesia', 'Església', 'Church'),
 'Water sports': ('ocio', 'Deportes náuticos', 'Esports nàutics', 'Water sports'),
 'Cultural center': ('ocio', 'Centro cultural', 'Centre cultural', 'Cultural centre'),
 'Art center': ('ocio', 'Centro de arte', 'Centre d’art', 'Arts centre'),
 'Museum': ('ocio', 'Museo', 'Museu', 'Museum'),
 'Theatre': ('ocio', 'Teatro', 'Teatre', 'Theatre'),
 'Social club': ('ocio', 'Casino y ateneo', 'Casino i ateneu', 'Social club'),
}
SECTIONS = [
 ('comer', 'Comer y beber', 'Menjar i beure', 'Eat & drink'),
 ('dormir', 'Dormir', 'Dormir', 'Stay'),
 ('compras', 'Tiendas', 'Botigues', 'Shops'),
 ('ocio', 'Ocio y cultura', 'Lleure i cultura', 'Leisure & culture'),
 ('servicios', 'Servicios', 'Serveis', 'Services'),
]

def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60]

def load(slug):
    p = f'{GEN}/dir/{slug}.txt'
    if not os.path.exists(p):
        return []
    out, seen = [], set()
    for line in open(p, encoding='utf-8'):
        if not line.strip():
            continue
        n, c, a, tel, web, r, v, la, lo, cid = [x.strip() for x in line.rstrip('\n').split('|')]
        if c not in TYPES:
            raise SystemExit(f'{slug}: tipo sin traducir: {c}')
        s = slugify(n)
        while s in seen:
            s += '-2'
        seen.add(s)
        out.append(dict(name=n, type=c, sec=TYPES[c][0], lab=TYPES[c][1:], addr=a, tel=tel, web=web,
                        rating=float(r), votes=int(v), lat=float(la), lon=float(lo), cid=cid, slug=s))
    out.sort(key=lambda x: (-x['votes']))
    return out
