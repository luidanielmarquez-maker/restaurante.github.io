from http.server import HTTPServer, BaseHTTPRequestHandler

class MemosFoodHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(self.get_html().encode('utf-8'))
        elif self.path.startswith('/img/'):
            self.serve_image(self.path[5:])
        else:
            self.send_response(404)
            self.end_headers()
    
    def serve_image(self, filename):
        try:
            with open(filename, 'rb') as f:
                self.send_response(200)
                if filename.endswith(('.jpg', '.jpeg')):
                    self.send_header('Content-type', 'image/jpeg')
                elif filename.endswith('.png'):
                    self.send_header('Content-type', 'image/png')
                self.end_headers()
                self.wfile.write(f.read())
        except:
            self.send_response(404)
            self.end_headers()
    
    def get_html(self):
        return """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Memo's Food - Restaurante</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #1a1a1a; color: #fff; }
        header { background: #000; padding: 20px 40px; display: flex; justify-content: space-between; align-items: center; border-bottom: 4px solid #ff6b00; }
        .header-left, .header-right { flex: 1; display: flex; gap: 20px; }
        .header-right { justify-content: flex-end; }
        .header-icon { width: 80px; height: 80px; background: #ff6b00; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 40px; border: 3px solid #fff; }
        .logo-center { flex: 0 0 auto; text-align: center; }
        .logo-center img { max-width: 350px; height: auto; }
        .banner { background: linear-gradient(135deg, #ff6b00 0%, #ff8c00 100%); padding: 40px 20px; text-align: center; box-shadow: 0 4px 15px rgba(255,107,0,0.3); }
        .banner h2 { font-size: 32px; color: #000; margin-bottom: 10px; }
        .banner p { font-size: 18px; color: #1a1a1a; }
        .container { max-width: 1200px; margin: 40px auto; padding: 20px; }
        .section-title { text-align: center; color: #ff6b00; font-size: 40px; margin: 50px 0 30px 0; text-transform: uppercase; border-bottom: 3px solid #ff6b00; padding-bottom: 15px; }
        .menu-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; padding: 20px; }
        .menu-item { background: #2a2a2a; border-radius: 15px; overflow: hidden; transition: transform 0.3s, box-shadow 0.3s; border: 3px solid #ff6b00; cursor: pointer; }
        .menu-item:hover { transform: translateY(-10px); box-shadow: 0 10px 30px rgba(255,107,0,0.5); }
        .menu-item img { width: 100%; height: 280px; object-fit: cover; border-bottom: 3px solid #ff6b00; }
        .menu-content { padding: 20px; text-align: center; }
        .menu-item h3 { color: #ff6b00; font-size: 24px; margin-bottom: 10px; text-transform: uppercase; }

        .modal { display: none; position: fixed; z-index: 1000; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.95); }
        .modal-content { background: #2a2a2a; margin: 3% auto; padding: 0; border: 4px solid #ff6b00; border-radius: 20px; width: 90%; max-width: 900px; max-height: 90vh; overflow-y: auto; }
        .modal-header { background: linear-gradient(135deg, #ff6b00 0%, #ff8c00 100%); padding: 25px; border-radius: 16px 16px 0 0; }
        .modal-header h2 { color: #000; margin: 0; font-size: 32px; }
        .close { color: #000; float: right; font-size: 40px; font-weight: bold; cursor: pointer; line-height: 30px; }
        .close:hover { color: #fff; }
        .modal-body { padding: 30px; }
        .modal-body img { width: 100%; height: 450px; object-fit: cover; border-radius: 10px; margin-bottom: 20px; border: 2px solid #ff6b00; }
        .modal-description { font-size: 19px; line-height: 1.9; color: #ddd; margin-bottom: 20px; text-align: left; }

        .gallery-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 25px; padding: 20px; }
        .gallery-item { border-radius: 15px; overflow: hidden; border: 3px solid #ff6b00; transition: transform 0.3s; }
        .gallery-item:hover { transform: scale(1.05); }
        .gallery-item img { width: 100%; height: 320px; object-fit: cover; display: block; }
        .founder-section { background: #2a2a2a; border-radius: 20px; padding: 50px; margin: 50px 20px; border: 3px solid #ff6b00; display: flex; align-items: center; gap: 50px; flex-wrap: wrap; }
        .founder-image { flex: 1; min-width: 320px; text-align: center; }
        .founder-image img { width: 100%; max-width: 450px; border-radius: 15px; border: 3px solid #ff6b00; }
        .founder-text { flex: 2; min-width: 320px; }
        .founder-text h2 { color: #ff6b00; font-size: 38px; margin-bottom: 25px; }
        .founder-text p { font-size: 19px; line-height: 1.9; color: #ddd; margin-bottom: 18px; }
        footer { background: #000; text-align: center; padding: 35px; margin-top: 50px; border-top: 3px solid #ff6b00; }
        footer p { color: #ff6b00; font-size: 17px; margin: 8px 0; }
    </style>
</head>
<body>
    <header>
        <div class="header-left">
            <div class="header-icon">🍕</div>
            <div class="header-icon">🍗</div>
        </div>
        <div class="logo-center"><img src="/img/logo.jpg" alt="Memo's Food"></div>
        <div class="header-right">
            <div class="header-icon">🍝</div>
            <div class="header-icon">🍝</div>
        </div>
    </header>
    <div class="banner">
        <h2>🍕 Bienvenidos a Memo's Food 🍕</h2>
        <p>El mejor sabor venezolano en cada plato</p>
    </div>
    <div class="container">
        <h2 class="section-title">📋 Nuestro Menú</h2>
        <div class="menu-grid">
            <div class="menu-item" onclick="openModal('pollo-frito')">
                <img src="/img/pollo_frito.jpg" alt="Pollo Frito">
                <div class="menu-content"><h3>Pollo Frito</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pollo-gratinado')">
                <img src="/img/pollo_gratinado.jpg" alt="Pollo Gratinado">
                <div class="menu-content"><h3>Pollo Gratinado</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pasta')">
                <img src="/img/pasta_bolonesa.jpg" alt="Pasta Boloñesa">
                <div class="menu-content"><h3>Pasta Boloñesa</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pabellon')">
                <img src="/img/pabellon.jpg" alt="Pabellón">
                <div class="menu-content"><h3>Pabellón Criollo</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('bollitos')">
                <img src="/img/bollitos_pelones.jpg" alt="Bollitos">
                <div class="menu-content"><h3>Bollitos Pelones</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pasticho')">
                <img src="https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=500" alt="Pasticho">
                <div class="menu-content"><h3>Pasticho</h3></div>
            </div>
        </div>
        <h2 class="section-title">🍕 Nuestras Pizzas</h2>
        <div class="menu-grid">
            <div class="menu-item" onclick="openModal('pizza1')">
                <img src="/img/pizza1.jpg" alt="Pizza 1">
                <div class="menu-content"><h3>Pizza Peperoni</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pizza2')">
                <img src="/img/pizza2.jpg" alt="Pizza 2">
                <div class="menu-content"><h3>Pizza Hawaiana</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pizza3')">
                <img src="/img/pizza3.jpg" alt="Pizza 3">
                <div class="menu-content"><h3>Pizza BBQ</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pizza4')">
                <img src="/img/pizza4.jpg" alt="Pizza 4">
                <div class="menu-content"><h3>Pizza Mixta</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pizza5')">
                <img src="/img/pizza5.jpg" alt="Pizza 5">
                <div class="menu-content"><h3>Pizza Cuatro Quesos</h3></div>
            </div>
            <div class="menu-item" onclick="openModal('pizza6')">
                <img src="/img/pizza6.jpg" alt="Pizza 6">
                <div class="menu-content"><h3>Pizza Especial</h3></div>
            </div>
        </div>
        <h2 class="section-title">📷 Galería</h2>
        <div class="gallery-grid">
            <div class="gallery-item"><img src="/img/interior1.jpg" alt="Interior 1"></div>
            <div class="gallery-item"><img src="/img/interior2.jpg" alt="Interior 2"></div>
            <div class="gallery-item"><img src="/img/interior3.jpg" alt="Interior 3"></div>
            <div class="gallery-item"><img src="/img/interior4.jpg" alt="Interior 4"></div>
            <div class="gallery-item"><img src="/img/interior5.jpg" alt="Interior 5"></div>
            <div class="gallery-item"><img src="/img/interior6.jpg" alt="Interior 6"></div>
        </div>
        <div class="founder-section">
            <div class="founder-image"><img src="/img/fundador.jpg" alt="Fundador"></div>
            <div class="founder-text">
                <h2>👨‍🍳 Nuestro Fundador - Memo</h2>
                <p>Memo fundó este restaurante con un sueño: llevar el auténtico sabor venezolano a cada mesa. Con trabajo duro, pasión y dedicación, transformó una pequeña idea en Memo's Food.</p>
                <p>Cada pizza, cada plato que servimos lleva su espíritu emprendedor y su amor por la cocina. Su historia nos enseña que con esfuerzo y perseverancia, los sueños se hacen realidad.</p>
                <p style="color: #ff6b00; font-size: 22px; font-weight: bold;">"El éxito no es casualidad, es dedicación y trabajo constante."</p>
                <p style="font-size: 20px;"><strong></strong> </p>
            </div>
        </div>
    </div>
    <div id="pollo-frito" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pollo-frito')">&times;</span><h2>Pollo Frito</h2></div><div class="modal-body"><img src="/img/pollo_frito.jpg"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Pollo frito crujiente dorado<br>• Arroz blanco con zanahoria<br>• Ensalada de repollo fresca<br>• Tajadas de plátano maduro<br>• Porción abundante</div></div></div></div>
    <div id="pollo-gratinado" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pollo-gratinado')">&times;</span><h2>Pollo Gratinado</h2></div><div class="modal-body"><img src="/img/pollo_gratinado.jpg"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Pollo gratinado con queso<br>• Arroz blanco<br>• Ensalada fresca<br>• Plátano maduro horneado<br>• Salsa especial</div></div></div></div>
    <div id="pasta" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pasta')">&times;</span><h2>Pasta Boloñesa</h2></div><div class="modal-body"><img src="/img/pasta_bolonesa.jpg"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Pasta al dente<br>• Salsa boloñesa con carne<br>• Queso parmesano<br>• Pan de ajo<br>• Albahaca fresca</div></div></div></div>
    <div id="pabellon" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pabellon')">&times;</span><h2>Pabellón Criollo</h2></div><div class="modal-body"><img src="/img/pabellon.jpg"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Carne mechada<br>• Arroz blanco<br>• Caraotas negras<br>• Tajadas de plátano<br>• Plato típico venezolano</div></div></div></div>
    <div id="bollitos" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('bollitos')">&times;</span><h2>Bollitos Pelones</h2></div><div class="modal-body"><img src="/img/bollitos_pelones.jpg"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Bollitos rellenos<br>• Carne molida guisada<br>• Salsa criolla<br>• Queso gratinado<br>• Tradicional venezolano</div></div></div></div>
    <div id="pasticho" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pasticho')">&times;</span><h2>Pasticho</h2></div><div class="modal-body"><img src="https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=800"><div class="modal-description"><strong>🍽️ Incluye:</strong><br><br>• Capas de pasta gratinada<br>• Carne molida<br>• Salsa bechamel<br>• Queso gratinado<br>• Pan de ajo</div></div></div></div>
    <div id="pizza1" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza1')">&times;</span><h2>Pizza Peperoni</h2></div><div class="modal-body"><img src="/img/pizza1.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Masa artesanal<br>• Salsa de tomate casera<br>• Queso mozzarella<br>• Peperoni premium<br>• Aceitunas y orégano</div></div></div></div>
    <div id="pizza2" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza2')">&times;</span><h2>Pizza Hawaiana</h2></div><div class="modal-body"><img src="/img/pizza2.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Masa tradicional<br>• Jamón ahumado<br>• Piña dulce<br>• Doble queso<br>• Salsa especial</div></div></div></div>
    <div id="pizza3" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza3')">&times;</span><h2>Pizza BBQ</h2></div><div class="modal-body"><img src="/img/pizza3.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Masa artesanal<br>• Salsa BBQ<br>• Carne mechada<br>• Cebolla y cilantro<br>• Extra queso</div></div></div></div>
    <div id="pizza4" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza4')">&times;</span><h2>Pizza Mixta</h2></div><div class="modal-body"><img src="/img/pizza4.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Jamón, peperoni y salchichón<br>• Champiñones<br>• Pimentón y cebolla<br>• Triple queso<br>• Masa premium</div></div></div></div>
    <div id="pizza5" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza5')">&times;</span><h2>Pizza Cuatro Quesos</h2></div><div class="modal-body"><img src="/img/pizza5.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Mozzarella, parmesano<br>• Provolone y queso azul<br>• Salsa blanca<br>• Orégano fresco<br>• Extra gratinado</div></div></div></div>
    <div id="pizza6" class="modal"><div class="modal-content"><div class="modal-header"><span class="close" onclick="closeModal('pizza6')">&times;</span><h2>Pizza Especial</h2></div><div class="modal-body"><img src="/img/pizza6.jpg"><div class="modal-description"><strong>🍕 Incluye:</strong><br><br>• Peperoni premium<br>• Pimentón verde<br>• Queso derretido<br>• Masa crujiente<br>• Especias italianas</div></div></div></div>
    <footer>
        <p>© 2024 MEMO'S FOOD - Todos los derechos reservados</p>
        <p>📍 Venezuela, Maracaibo <p>🍕 @memo.pizzeria en redes sociales</p><div style="margin-top: 20px;">
            <a href="https://w.app/memosfood" target="_blank" style="background: #25D366; color: #fff; padding: 15px 40px; border-radius: 30px; text-decoration: none; font-size: 20px; font-weight: bold; display: inline-block; transition: transform 0.3s, box-shadow 0.3s;">
                📱 WhatsApp - Pedidos y Delivery</p> 

        

    </footer>
    <script>
        function openModal(id) { document.getElementById(id).style.display = "block"; document.body.style.overflow = "hidden"; }
        function closeModal(id) { document.getElementById(id).style.display = "none"; document.body.style.overflow = "auto"; }
        window.onclick = function(e) { if (e.target.classList.contains('modal')) { e.target.style.display = "none"; document.body.style.overflow = "auto"; }}
    </script>
</body>
</html>"""
    
    def log_message(self, format, *args):
        pass

def run():
    port = 8000
    server = HTTPServer(('localhost', port), MemosFoodHandler)
    print("=" * 70)
    print("🍕 MEMO'S FOOD - Servidor Iniciado 🍕")
    print("=" * 70)
    print(f"✅ http://localhost:{port}")
    print("=" * 70)
    print("⚠️  Ctrl+C para detener")
    print("=" * 70)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ Detenido")
        server.shutdown()

if __name__ == '__main__':
    run()