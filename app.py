from flask import Flask, render_template_string, jsonify, request

app = Flask(__name__)

# ── Productos en memoria (puedes reemplazar con una base de datos) ──
products = [
    {"id": i + 1, "name": "", "price": "", "category": "Camisas", "src": None, "badge": ""}
    for i in range(6)
]

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MAISON — Camisas & Gorras</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,700;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<style>
  :root {
    --black: #0A0A0A;
    --white: #F7F5F2;
    --gold: #C9A84C;
    --gold-light: #E8D5A3;
    --gray-mid: #6B6B6B;
    --gray-light: #D8D4CE;
    --gray-bg: #EDEBE7;
    --surface: #FAFAF8;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    font-family: 'Inter', sans-serif;
    background: var(--white);
    color: var(--black);
    font-weight: 300;
  }

  /* ── NAV ── */
  nav {
    position: sticky; top: 0; z-index: 100;
    display: flex; align-items: center; justify-content: space-between;
    padding: 1.2rem 4rem;
    background: var(--white);
    border-bottom: 1px solid var(--gray-light);
    backdrop-filter: blur(4px);
  }

  .nav-logo {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    color: var(--black);
    text-decoration: none;
  }

  .nav-links {
    display: flex; gap: 2.5rem;
    list-style: none;
  }

  .nav-links a {
    text-decoration: none;
    font-size: 0.8rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--gray-mid);
    transition: color 0.2s;
  }

  .nav-links a:hover { color: var(--black); }

  .nav-actions {
    display: flex; gap: 1.5rem; align-items: center;
  }

  .btn-admin {
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    background: var(--black);
    color: var(--white);
    border: none;
    padding: 0.6rem 1.4rem;
    cursor: pointer;
    transition: background 0.2s;
    font-family: 'Inter', sans-serif;
    font-weight: 400;
  }

  .btn-admin:hover { background: var(--gold); color: var(--black); }

  /* ── HERO ── */
  .hero {
    display: grid;
    grid-template-columns: 1fr 1fr;
    min-height: 85vh;
    overflow: hidden;
  }

  .hero-text {
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 6rem 5rem 6rem 4rem;
    background: var(--white);
  }

  .hero-eyebrow {
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 1.5rem;
    font-weight: 400;
  }

  .hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 4.5rem;
    line-height: 1.05;
    font-weight: 400;
    margin-bottom: 1.8rem;
    color: var(--black);
  }

  .hero-title em { font-style: italic; color: var(--gold); }

  .hero-sub {
    font-size: 0.95rem;
    line-height: 1.8;
    color: var(--gray-mid);
    max-width: 380px;
    margin-bottom: 3rem;
    font-weight: 300;
  }

  .hero-cta { display: flex; gap: 1.2rem; flex-wrap: wrap; }

  .btn-primary {
    font-size: 0.8rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    background: var(--black);
    color: var(--white);
    border: 1px solid var(--black);
    padding: 1rem 2.5rem;
    cursor: pointer;
    transition: all 0.2s;
    font-family: 'Inter', sans-serif;
    font-weight: 400;
  }

  .btn-primary:hover { background: var(--gold); border-color: var(--gold); color: var(--black); }

  .btn-outline {
    font-size: 0.8rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    background: transparent;
    color: var(--black);
    border: 1px solid var(--gray-light);
    padding: 1rem 2.5rem;
    cursor: pointer;
    transition: all 0.2s;
    font-family: 'Inter', sans-serif;
    font-weight: 400;
  }

  .btn-outline:hover { border-color: var(--black); }

  .hero-image {
    background: var(--gray-bg);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    position: relative;
  }

  .hero-placeholder { text-align: center; color: var(--gray-mid); }
  .hero-placeholder-icon { font-size: 4rem; margin-bottom: 1rem; opacity: 0.3; }
  .hero-placeholder p { font-size: 0.8rem; letter-spacing: 0.1em; text-transform: uppercase; opacity: 0.4; }

  .hero-img-display { width: 100%; height: 100%; object-fit: cover; display: none; }

  /* ── COLECCIÓN ── */
  .section { padding: 6rem 4rem; }

  .section-header {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 3rem;
    border-bottom: 1px solid var(--gray-light);
    padding-bottom: 1.5rem;
  }

  .section-title { font-family: 'Playfair Display', serif; font-size: 2.5rem; font-weight: 400; }

  .section-tag {
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--gold);
    background: rgba(201,168,76,0.1);
    padding: 0.4rem 1rem;
    border: 1px solid rgba(201,168,76,0.3);
  }

  /* ── PRODUCT GRID ── */
  .product-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 2rem;
  }

  .product-card {
    background: var(--surface);
    border: 1px solid var(--gray-light);
    transition: transform 0.25s, box-shadow 0.25s;
    cursor: pointer;
    position: relative;
    overflow: hidden;
  }

  .product-card:hover { transform: translateY(-4px); box-shadow: 0 12px 40px rgba(0,0,0,0.08); }

  .product-card-img { width: 100%; aspect-ratio: 3/4; object-fit: cover; display: block; background: var(--gray-bg); }

  .product-card-empty {
    width: 100%;
    aspect-ratio: 3/4;
    background: var(--gray-bg);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    gap: 0.5rem;
    color: var(--gray-mid);
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
  }

  .product-card-body { padding: 1.2rem; }

  .product-card-name { font-family: 'Playfair Display', serif; font-size: 1.05rem; margin-bottom: 0.4rem; font-weight: 400; }
  .product-card-price { font-size: 0.9rem; color: var(--gray-mid); letter-spacing: 0.05em; }

  .product-card-badge {
    position: absolute; top: 1rem; left: 1rem;
    background: var(--black); color: var(--white);
    font-size: 0.65rem; letter-spacing: 0.12em;
    text-transform: uppercase; padding: 0.3rem 0.7rem;
  }

  /* ── BANNER CONTACTO ── */
  .contact-banner {
    background: var(--black); color: var(--white);
    text-align: center; padding: 1.2rem;
    font-size: 0.75rem; letter-spacing: 0.2em;
    text-transform: uppercase;
    display: flex; align-items: center; justify-content: center; gap: 1.5rem;
  }
  .contact-banner a { color: var(--gold); text-decoration: none; }
  .contact-banner a:hover { text-decoration: underline; }

  /* ── CATEGORÍAS ── */
  .categories-strip {
    background: var(--surface);
    border-top: 1px solid var(--gray-light);
    border-bottom: 1px solid var(--gray-light);
    padding: 1.5rem 4rem;
    display: flex; gap: 3rem; overflow-x: auto;
  }

  .cat-btn {
    font-size: 0.75rem; letter-spacing: 0.12em; text-transform: uppercase;
    background: none; border: none; cursor: pointer;
    color: var(--gray-mid); white-space: nowrap;
    padding: 0.4rem 0; border-bottom: 1.5px solid transparent;
    transition: all 0.2s; font-family: 'Inter', sans-serif; font-weight: 400;
  }
  .cat-btn:hover, .cat-btn.active { color: var(--black); border-bottom-color: var(--gold); }

  /* ── FOOTER ── */
  footer {
    background: var(--black); color: rgba(247,245,242,0.6);
    padding: 4rem;
    display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 3rem;
  }
  footer h4 { font-family: 'Playfair Display', serif; color: var(--white); font-size: 1.3rem; font-weight: 400; margin-bottom: 1rem; }
  footer ul { list-style: none; }
  footer ul li { font-size: 0.82rem; margin-bottom: 0.6rem; line-height: 1.6; }
  footer ul li a { color: rgba(247,245,242,0.5); text-decoration: none; transition: color 0.2s; }
  footer ul li a:hover { color: var(--gold); }
  footer p { font-size: 0.82rem; line-height: 1.8; }

  .footer-bottom {
    background: var(--black); border-top: 1px solid rgba(255,255,255,0.1);
    padding: 1.2rem 4rem;
    display: flex; justify-content: space-between; align-items: center;
    font-size: 0.72rem; color: rgba(247,245,242,0.3); letter-spacing: 0.05em;
  }

  .toast {
    position: fixed; bottom: 2rem; left: 50%;
    transform: translateX(-50%) translateY(100px);
    background: var(--black); color: var(--white);
    padding: 0.9rem 2rem; font-size: 0.8rem;
    letter-spacing: 0.1em; text-transform: uppercase;
    border-left: 3px solid var(--gold); transition: transform 0.3s ease; z-index: 300;
  }
  .toast.show { transform: translateX(-50%) translateY(0); }

  @media (max-width: 900px) {
    nav { padding: 1rem 1.5rem; }
    .nav-links { display: none; }
    .hero { grid-template-columns: 1fr; }
    .hero-image { min-height: 50vw; }
    .hero-text { padding: 3rem 1.5rem; }
    .hero-title { font-size: 3rem; }
    .section { padding: 4rem 1.5rem; }
    .categories-strip { padding: 1rem 1.5rem; }
    footer { grid-template-columns: 1fr 1fr; padding: 2.5rem 1.5rem; }
    .footer-bottom { padding: 1rem 1.5rem; flex-direction: column; gap: 0.5rem; text-align: center; }
  }
</style>
</head>
<body>

<!-- ── CONTACT BANNER ── -->
<div class="contact-banner">
  <span>✦</span>
  <a href="https://www.instagram.com/juanjosegiraldo1234?igsh=MTA1OHphNm5pczliZg==" target="_blank">@juanjosegiraldo1234</a>
  <span style="color:var(--gray-mid)">·</span>
  <a href="https://wa.me/573216445069" target="_blank">WhatsApp 321 644 5069</a>
  <span>✦</span>
</div>

<!-- ── NAV ── -->
<nav>
  <a class="nav-logo" href="#">MAISON</a>
  <ul class="nav-links">
    <li><a href="#camisas">Camisas</a></li>
    <li><a href="#gorras">Gorras</a></li>
    <li><a href="https://www.instagram.com/juanjosegiraldo1234?igsh=MTA1OHphNm5pczliZg==" target="_blank">Instagram</a></li>
    <li><a href="https://wa.me/573216445069" target="_blank">WhatsApp</a></li>
  </ul>
  <div class="nav-actions">
    <a href="https://wa.me/573216445069" target="_blank" class="btn-admin">Pedir ahora</a>
  </div>
</nav>

<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-text">
    <p class="hero-eyebrow">Nueva llegada · 2025</p>
    <h1 class="hero-title">Camisas &amp;<br>gorras que <em>definen</em></h1>
    <p class="hero-sub">Diseños frescos con carácter propio. Camisas y gorras que completan tu look — piezas únicas, estilo auténtico.</p>
    <div class="hero-cta">
      <button class="btn-primary" onclick="document.getElementById('coleccion').scrollIntoView({behavior:'smooth'})">Ver colección</button>
      <button class="btn-outline" onclick="filterCat(document.querySelector('[data-cat=Gorras]'),'Gorras')">Ver gorras</button>
    </div>
  </div>
  <div class="hero-image" id="heroImageContainer">
    <img id="heroImgDisplay" class="hero-img-display" alt="Imagen principal de la tienda">
    <div class="hero-placeholder" id="heroPlaceholder">
      <div class="hero-placeholder-icon">🖼</div>
      <p>Foto principal</p>
    </div>
  </div>
</section>

<!-- ── CATEGORÍAS ── -->
<div class="categories-strip">
  <button class="cat-btn active" data-cat="Todos" onclick="filterCat(this,'Todos')">Todos</button>
  <button class="cat-btn" data-cat="Camisas" onclick="filterCat(this,'Camisas')">Camisas</button>
  <button class="cat-btn" data-cat="Gorras" onclick="filterCat(this,'Gorras')">Gorras</button>
</div>

<!-- ── COLECCIÓN ── -->
<section class="section" id="coleccion">
  <div class="section-header">
    <h2 class="section-title">Nuestra colección</h2>
    <span class="section-tag">Camisas &amp; Gorras</span>
  </div>
  <div class="product-grid" id="productGrid"></div>
</section>

<!-- ── FOOTER ── -->
<footer>
  <div>
    <h4>MAISON</h4>
    <p>Camisas y gorras con carácter propio. Piezas seleccionadas con criterio y pasión por el estilo auténtico.</p>
    <div style="display:flex;gap:1rem;margin-top:1.5rem;">
      <a href="https://www.instagram.com/juanjosegiraldo1234?igsh=MTA1OHphNm5pczliZg==" target="_blank"
         style="display:flex;align-items:center;gap:0.5rem;color:var(--gold);font-size:0.8rem;text-decoration:none;letter-spacing:0.05em;">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <rect x="2" y="2" width="20" height="20" rx="5"/>
          <circle cx="12" cy="12" r="5"/>
          <circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>
        </svg>
        @juanjosegiraldo1234
      </a>
    </div>
    <div style="margin-top:0.8rem;">
      <a href="https://wa.me/573216445069" target="_blank"
         style="display:flex;align-items:center;gap:0.5rem;color:var(--gold);font-size:0.8rem;text-decoration:none;letter-spacing:0.05em;">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>
        </svg>
        321 644 5069
      </a>
    </div>
  </div>
  <div>
    <h4 style="font-size:0.75rem;letter-spacing:0.15em;text-transform:uppercase;font-family:'Inter',sans-serif;color:rgba(247,245,242,0.4);">Tienda</h4>
    <ul>
      <li><a href="#coleccion">Colección</a></li>
      <li><a href="#" onclick="filterCat(document.querySelector('[data-cat=Camisas]'),'Camisas');return false;">Camisas</a></li>
      <li><a href="#" onclick="filterCat(document.querySelector('[data-cat=Gorras]'),'Gorras');return false;">Gorras</a></li>
    </ul>
  </div>
  <div>
    <h4 style="font-size:0.75rem;letter-spacing:0.15em;text-transform:uppercase;font-family:'Inter',sans-serif;color:rgba(247,245,242,0.4);">Ayuda</h4>
    <ul>
      <li><a href="https://wa.me/573216445069" target="_blank">Tallas</a></li>
      <li><a href="https://wa.me/573216445069" target="_blank">Pedidos</a></li>
      <li><a href="https://wa.me/573216445069" target="_blank">Contacto</a></li>
    </ul>
  </div>
  <div>
    <h4 style="font-size:0.75rem;letter-spacing:0.15em;text-transform:uppercase;font-family:'Inter',sans-serif;color:rgba(247,245,242,0.4);">Síguenos</h4>
    <ul>
      <li><a href="https://www.instagram.com/juanjosegiraldo1234?igsh=MTA1OHphNm5pczliZg==" target="_blank">Instagram</a></li>
      <li><a href="https://wa.me/573216445069" target="_blank">WhatsApp</a></li>
    </ul>
  </div>
</footer>
<div class="footer-bottom">
  <span>© 2025 MAISON. Todos los derechos reservados.</span>
  <span>Diseño con ♥ para la moda</span>
</div>

<!-- Toast -->
<div class="toast" id="toast"></div>

<script>
  let activeCategory = 'Todos';

  async function loadProducts() {
    const res = await fetch('/api/products');
    return res.json();
  }

  async function renderProducts() {
    const products = await loadProducts();
    const grid = document.getElementById('productGrid');
    const toShow = products.filter(p => activeCategory === 'Todos' || p.category === activeCategory);
    if (toShow.length === 0) {
      grid.innerHTML = `<div style="grid-column:1/-1;text-align:center;padding:4rem;color:var(--gray-mid);font-size:0.9rem;letter-spacing:0.1em;text-transform:uppercase">No hay productos en esta categoría aún</div>`;
      return;
    }
    grid.innerHTML = toShow.map(p => `
      <div class="product-card">
        ${p.badge ? `<span class="product-card-badge">${p.badge}</span>` : ''}
        ${p.src
          ? `<img class="product-card-img" src="${p.src}" alt="${p.name}">`
          : `<div class="product-card-empty"><span style="font-size:2rem;opacity:0.25">${p.category === 'Gorras' ? '🧢' : '👕'}</span><span>Foto pendiente</span></div>`
        }
        <div class="product-card-body">
          <p class="product-card-name">${p.name || 'Sin nombre'}</p>
          <p class="product-card-price">${p.price ? '$' + p.price : '—'}</p>
        </div>
      </div>
    `).join('');
  }

  function filterCat(btn, cat) {
    document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    activeCategory = cat;
    renderProducts();
  }

  renderProducts();
</script>
</body>
</html>
"""


# ─────────────────────────────────────────
# Rutas
# ─────────────────────────────────────────

@app.route("/")
def index():
    """Página principal de la tienda."""
    return render_template_string(HTML)


@app.route("/api/products", methods=["GET"])
def get_products():
    """Devuelve todos los productos como JSON."""
    return jsonify(products)


@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    """Devuelve un producto por ID."""
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify(product)


@app.route("/api/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    """Actualiza un producto existente."""
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    data = request.get_json()
    for key in ("name", "price", "category", "src", "badge"):
        if key in data:
            product[key] = data[key]
    return jsonify(product)


@app.route("/api/products", methods=["POST"])
def create_product():
    """Crea un nuevo producto."""
    data = request.get_json()
    new_id = max(p["id"] for p in products) + 1 if products else 1
    new_product = {
        "id": new_id,
        "name": data.get("name", ""),
        "price": data.get("price", ""),
        "category": data.get("category", "Camisas"),
        "src": data.get("src", None),
        "badge": data.get("badge", ""),
    }
    products.append(new_product)
    return jsonify(new_product), 201


@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    """Elimina un producto por ID."""
    global products
    original_count = len(products)
    products = [p for p in products if p["id"] != product_id]
    if len(products) == original_count:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"deleted": product_id})


# ─────────────────────────────────────────
# Arranque
# ─────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, port=5000)
