from flask import Flask, jsonify, request, send_from_directory
import os

app = Flask(__name__, static_folder='static')

# Base de dados de presentes
GIFTS = [
    # ===== BEBÊS (0-2 anos) =====
    {"name": "Mordedor de Silicone", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 25.0, "style": "educativo", "image": "🦷", "description": "Mordedor seguro e colorido para aliviar a gengiva"},
    {"name": "Tapete de Atividades", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 120.0, "style": "educativo", "image": "🎪", "description": "Tapete colorido com brinquedos pendurados para estimulação sensorial"},
    {"name": "Boneca de Pano", "age_min": 0, "age_max": 2, "gender": "feminino", "price": 45.0, "style": "criativo", "image": "🧸", "description": "Boneca macia e segura para os primeiros abraços"},
    {"name": "Carrinho de Empurrar", "age_min": 0, "age_max": 2, "gender": "masculino", "price": 60.0, "style": "esportivo", "image": "🚗", "description": "Carrinho colorido para incentivar os primeiros passos"},
    {"name": "Livro de Banho", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 20.0, "style": "educativo", "image": "📖", "description": "Livro impermeável com figuras coloridas para o banho"},
    {"name": "Mobile Musical", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 85.0, "style": "educativo", "image": "🎵", "description": "Mobile com melodias suaves e projeção de estrelas no teto"},
    {"name": "Cubo de Atividades", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 90.0, "style": "educativo", "image": "🎲", "description": "Cubo multissensorial com formas, cores e texturas"},
    {"name": "Pelúcia Musical", "age_min": 0, "age_max": 2, "gender": "feminino", "price": 55.0, "style": "criativo", "image": "🐻", "description": "Ursinho de pelúcia que toca canções de ninar"},
    {"name": "Andador de Empurrar", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 150.0, "style": "esportivo", "image": "🚶", "description": "Andador com painel de atividades e rodinhas seguras"},
    {"name": "Kit de Chocalhos", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 35.0, "style": "educativo", "image": "🎼", "description": "Conjunto com 5 chocalhos de diferentes texturas e sons"},
    {"name": "Blocos de Empilhar", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 40.0, "style": "educativo", "image": "🏗️", "description": "Blocos macios e coloridos para empilhar e derrubar"},
    {"name": "Banheira Inflável", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 70.0, "style": "esportivo", "image": "🛁", "description": "Banheira divertida com brinquedos flutuantes inclusos"},
    {"name": "Tapete Musical de Piano", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 65.0, "style": "tecnológico", "image": "🎹", "description": "Tapete que toca notas musicais ao pisar"},
    {"name": "Kit Montessori", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 130.0, "style": "educativo", "image": "🧠", "description": "Caixa com objetos Montessori para desenvolvimento motor"},
    {"name": "Cavalinho de Balanço", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 200.0, "style": "esportivo", "image": "🐴", "description": "Cavalinho de pelúcia com balanço seguro e som"},

    # ===== CRIANÇAS PEQUENAS (3-5 anos) =====
    {"name": "Massinha de Modelar", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 35.0, "style": "criativo", "image": "🎨", "description": "Kit com 12 cores para soltar a imaginação"},
    {"name": "Quebra-Cabeça 30 peças", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 40.0, "style": "educativo", "image": "🧩", "description": "Quebra-cabeça com temas de animais"},
    {"name": "Boneca Princesa", "age_min": 3, "age_max": 5, "gender": "feminino", "price": 80.0, "style": "criativo", "image": "👸", "description": "Boneca com vestido de princesa e acessórios"},
    {"name": "Pista de Carrinhos", "age_min": 3, "age_max": 5, "gender": "masculino", "price": 95.0, "style": "esportivo", "image": "🏎️", "description": "Pista com loopings e 2 carrinhos inclusos"},
    {"name": "Kit de Pintura", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 55.0, "style": "criativo", "image": "🖌️", "description": "Cavalete com tintas, pincéis e aventais"},
    {"name": "Triciclo", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "🚲", "description": "Triciclo resistente com cestinha frontal"},
    {"name": "Jogo da Memória", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 30.0, "style": "educativo", "image": "🃏", "description": "Jogo da memória com figuras de frutas e animais"},
    {"name": "Cozinha Infantil", "age_min": 3, "age_max": 5, "gender": "feminino", "price": 250.0, "style": "criativo", "image": "🍳", "description": "Cozinha completa com fogão, pia e acessórios"},
    {"name": "Oficina de Ferramentas", "age_min": 3, "age_max": 5, "gender": "masculino", "price": 120.0, "style": "criativo", "image": "🔧", "description": "Bancada com ferramentas de brinquedo e peças para montar"},
    {"name": "Casinha de Bonecas", "age_min": 3, "age_max": 5, "gender": "feminino", "price": 300.0, "style": "criativo", "image": "🏠", "description": "Casa de bonecas de madeira com 3 andares e móveis"},
    {"name": "Piscina de Bolinhas", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 160.0, "style": "esportivo", "image": "🎾", "description": "Piscina inflável com 100 bolinhas coloridas"},
    {"name": "Tablet Educativo", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 130.0, "style": "tecnológico", "image": "📱", "description": "Tablet infantil com jogos educativos e controle parental"},
    {"name": "Fantasia de Super-Herói", "age_min": 3, "age_max": 5, "gender": "masculino", "price": 75.0, "style": "criativo", "image": "🦸", "description": "Fantasia completa com máscara e capa"},
    {"name": "Fantasia de Fada", "age_min": 3, "age_max": 5, "gender": "feminino", "price": 70.0, "style": "criativo", "image": "🧚", "description": "Vestido de fada com asas e varinha mágica"},
    {"name": "Binóculo Infantil", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 45.0, "style": "educativo", "image": "🔭", "description": "Binóculo resistente para pequenos exploradores"},
    {"name": "Lousa Mágica", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 50.0, "style": "educativo", "image": "✏️", "description": "Lousa que desenha com água e apaga sozinha"},
    {"name": "Kit de Jardinagem Infantil", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 60.0, "style": "educativo", "image": "🌱", "description": "Vasinhos, sementes e ferramentas para plantar"},
    {"name": "Patinete 3 Rodas", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 200.0, "style": "esportivo", "image": "🛴", "description": "Patinete com LED nas rodas e altura ajustável"},
    {"name": "Tenda Indígena", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 140.0, "style": "criativo", "image": "⛺", "description": "Tenda tipi com almofadas para leitura e brincadeiras"},
    {"name": "Dinossauro com Controle Remoto", "age_min": 3, "age_max": 5, "gender": "masculino", "price": 110.0, "style": "tecnológico", "image": "🦕", "description": "Dinossauro que anda, ruge e acende os olhos"},

    # ===== CRIANÇAS (6-9 anos) =====
    {"name": "LEGO Classic 500 peças", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 200.0, "style": "criativo", "image": "🧱", "description": "Caixa criativa com 500 peças coloridas"},
    {"name": "Jogo de Tabuleiro Detetive", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 85.0, "style": "educativo", "image": "🎲", "description": "Jogo de investigação para toda a família"},
    {"name": "Bola de Futebol Oficial", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 70.0, "style": "esportivo", "image": "⚽", "description": "Bola tamanho 4, ideal para crianças"},
    {"name": "Kit de Ciências", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 110.0, "style": "educativo", "image": "🔬", "description": "Kit com 30 experiências científicas seguras"},
    {"name": "Patins Infantil", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 150.0, "style": "esportivo", "image": "⛸️", "description": "Patins ajustáveis com equipamento de proteção"},
    {"name": "Kit de Bijuteria", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 65.0, "style": "criativo", "image": "💎", "description": "Kit para criar pulseiras e colares personalizados"},
    {"name": "Nerf Blaster", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 120.0, "style": "esportivo", "image": "🔫", "description": "Lançador de dardos de espuma com 20 dardos"},
    {"name": "Diário Secreto", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 45.0, "style": "criativo", "image": "📓", "description": "Diário com cadeado, canetas coloridas e adesivos"},
    {"name": "Drone Mini", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 250.0, "style": "tecnológico", "image": "🚁", "description": "Mini drone fácil de pilotar com proteção nas hélices"},
    {"name": "Microscópio Infantil", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 140.0, "style": "educativo", "image": "🔬", "description": "Microscópio com lâminas preparadas e luz LED"},
    {"name": "Kit de Mágica", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 80.0, "style": "criativo", "image": "🎩", "description": "Caixa com 50 truques de mágica e cartola"},
    {"name": "Cama Elástica Pequena", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 350.0, "style": "esportivo", "image": "🤸", "description": "Cama elástica 1,40m com rede de proteção"},
    {"name": "Relógio Digital Infantil", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 60.0, "style": "tecnológico", "image": "⌚", "description": "Relógio colorido resistente à água com alarme"},
    {"name": "Kit de Costura Infantil", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 55.0, "style": "criativo", "image": "🧵", "description": "Kit para costurar almofadinhas e bonequinhos de feltro"},
    {"name": "Pião Beylade Arena", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 90.0, "style": "esportivo", "image": "🌀", "description": "Arena com 2 piões de batalha e lançadores"},
    {"name": "Globo Terrestre Iluminado", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 100.0, "style": "educativo", "image": "🌍", "description": "Globo com iluminação que mostra constelações à noite"},
    {"name": "Walkie Talkie", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 75.0, "style": "tecnológico", "image": "📻", "description": "Par de walkie-talkies com alcance de 1km"},
    {"name": "Kit de Origami", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 40.0, "style": "criativo", "image": "🦢", "description": "Livro com 100 folhas coloridas e instruções de 50 modelos"},
    {"name": "Karaokê Infantil", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 130.0, "style": "tecnológico", "image": "🎤", "description": "Microfone Bluetooth com caixa de som e luzes LED"},
    {"name": "Mesa de Futebol de Botão", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 95.0, "style": "esportivo", "image": "🏟️", "description": "Campo oficial com 2 times completos e goleiros"},
    {"name": "Aquário de Formigueiro", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 70.0, "style": "educativo", "image": "🐜", "description": "Formigueiro de gel transparente para observar as formigas"},
    {"name": "Câmera Infantil Digital", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 120.0, "style": "tecnológico", "image": "📷", "description": "Câmera resistente com filtros divertidos e cartão SD"},

    # ===== PRÉ-ADOLESCENTES (10-12 anos) =====
    {"name": "Fone de Ouvido Bluetooth", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 150.0, "style": "tecnológico", "image": "🎧", "description": "Fone sem fio com cores vibrantes e boa qualidade de som"},
    {"name": "Jogo de Xadrez Profissional", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 90.0, "style": "educativo", "image": "♟️", "description": "Tabuleiro de madeira com peças esculpidas"},
    {"name": "Skate Iniciante", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "🛹", "description": "Skate completo com design moderno para iniciantes"},
    {"name": "Kit de Robótica", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 220.0, "style": "tecnológico", "image": "🤖", "description": "Kit para montar e programar um robô básico"},
    {"name": "Câmera Instantânea", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 280.0, "style": "criativo", "image": "📸", "description": "Câmera que imprime fotos na hora com 10 filmes"},
    {"name": "Kit de Maquiagem Infantil", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 75.0, "style": "criativo", "image": "💄", "description": "Kit de maquiagem seguro e lavável com necessaire"},
    {"name": "Tênis de Corrida", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 200.0, "style": "esportivo", "image": "👟", "description": "Tênis leve e confortável para prática esportiva"},
    {"name": "Livro Harry Potter Box", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 250.0, "style": "educativo", "image": "📚", "description": "Coleção completa dos 7 livros em caixa especial"},
    {"name": "Tablet de Desenho Digital", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 300.0, "style": "tecnológico", "image": "✏️", "description": "Mesa digitalizadora para desenho no computador"},
    {"name": "Kit Arduino Iniciante", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 150.0, "style": "tecnológico", "image": "🔌", "description": "Placa Arduino com sensores, LEDs e manual de projetos"},
    {"name": "Jogo Banco Imobiliário", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 110.0, "style": "educativo", "image": "🏦", "description": "Clássico jogo de estratégia financeira para a família"},
    {"name": "Luva de Boxe Infantil", "age_min": 10, "age_max": 12, "gender": "masculino", "price": 85.0, "style": "esportivo", "image": "🥊", "description": "Par de luvas com saco de pancada portátil"},
    {"name": "Kit de Slime", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 60.0, "style": "criativo", "image": "🧪", "description": "Kit completo para fazer slimes com glitter e aromas"},
    {"name": "Jogo Minecraft para PC", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 120.0, "style": "tecnológico", "image": "⛏️", "description": "Licença digital do jogo mais criativo do mundo"},
    {"name": "Bicicleta Aro 20", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 500.0, "style": "esportivo", "image": "🚲", "description": "Bicicleta com marchas e amortecedor dianteiro"},
    {"name": "Kit de Desenho Mangá", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 70.0, "style": "criativo", "image": "✍️", "description": "Livro guia + marcadores + papel especial para mangá"},
    {"name": "Cubo Mágico Profissional", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 45.0, "style": "educativo", "image": "🟩", "description": "Cubo speed com giro suave e manual de solução"},
    {"name": "Kit de Espionagem", "age_min": 10, "age_max": 12, "gender": "masculino", "price": 95.0, "style": "tecnológico", "image": "🕵️", "description": "Óculos de visão noturna, tinta invisível e decodificador"},
    {"name": "Diário com Caneta UV", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 50.0, "style": "criativo", "image": "🔮", "description": "Diário com tinta invisível e caneta ultravioleta"},
    {"name": "Tênis de Rodinha LED", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "✨", "description": "Tênis com rodinhas retráteis e luzes que acendem ao andar"},
    {"name": "Enciclopédia Ilustrada", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 130.0, "style": "educativo", "image": "📖", "description": "Enciclopédia visual de ciência, natureza e espaço"},

    # ===== ADOLESCENTES (13-15 anos) =====
    {"name": "Echo Dot", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 250.0, "style": "tecnológico", "image": "🔊", "description": "Caixa de som inteligente com assistente de voz"},
    {"name": "Mochila Escolar Estilosa", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 160.0, "style": "criativo", "image": "🎒", "description": "Mochila resistente com compartimento para notebook"},
    {"name": "Kit de Astronomia", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 350.0, "style": "educativo", "image": "🔭", "description": "Telescópio iniciante com mapa estelar"},
    {"name": "Controle de Videogame", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 280.0, "style": "tecnológico", "image": "🎮", "description": "Controle sem fio compatível com PC e console"},
    {"name": "Tênis de Basquete", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 350.0, "style": "esportivo", "image": "🏀", "description": "Tênis de alta performance para quadra"},
    {"name": "Kit de Skincare", "age_min": 13, "age_max": 15, "gender": "feminino", "price": 120.0, "style": "criativo", "image": "🧴", "description": "Kit de cuidados com a pele para adolescentes"},
    {"name": "Luminária LED RGB", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 90.0, "style": "tecnológico", "image": "💡", "description": "Fita LED com controle remoto para decorar o quarto"},
    {"name": "Violão Acústico", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 300.0, "style": "criativo", "image": "🎸", "description": "Violão tamanho adulto para iniciantes com capa"},
    {"name": "Bicicleta Aro 26", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 800.0, "style": "esportivo", "image": "🚴", "description": "Bicicleta mountain bike com 21 marchas"},
    {"name": "Gift Card PlayStation", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 150.0, "style": "tecnológico", "image": "🎮", "description": "Cartão presente para comprar jogos na PSN"},
    {"name": "Teclado Mecânico Gamer", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 250.0, "style": "tecnológico", "image": "⌨️", "description": "Teclado RGB com switches mecânicos e anti-ghosting"},
    {"name": "Kit de Nail Art", "age_min": 13, "age_max": 15, "gender": "feminino", "price": 80.0, "style": "criativo", "image": "💅", "description": "Esmaltes, adesivos, glitters e ferramentas para unhas"},
    {"name": "Prancha de Surf Bodyboard", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 150.0, "style": "esportivo", "image": "🏄", "description": "Bodyboard profissional com leash"},
    {"name": "Headset Gamer", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 200.0, "style": "tecnológico", "image": "🎧", "description": "Headset com microfone, som surround e iluminação RGB"},
    {"name": "Caderno de Desenho Profissional", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 55.0, "style": "criativo", "image": "📒", "description": "Sketchbook A4 com 200 páginas e lápis grafite"},
    {"name": "Patinete Elétrico", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 900.0, "style": "esportivo", "image": "🛴", "description": "Patinete elétrico com 25km de autonomia"},
    {"name": "Curso de Inglês Online", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 180.0, "style": "educativo", "image": "🌍", "description": "Acesso anual a plataforma de idiomas com certificado"},
    {"name": "Kit de Fotografia", "age_min": 13, "age_max": 15, "gender": "feminino", "price": 200.0, "style": "criativo", "image": "📸", "description": "Tripé, ring light pequeno e lentes clip para celular"},
    {"name": "Raquete de Tênis", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "🎾", "description": "Raquete de grafite leve com capa e 3 bolas"},
    {"name": "Livro Box Percy Jackson", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 180.0, "style": "educativo", "image": "📚", "description": "Coleção completa com 5 livros em caixa colecionável"},
    {"name": "Mousepad Gamer XXL", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 70.0, "style": "tecnológico", "image": "🖱️", "description": "Mousepad grande com iluminação RGB nas bordas"},
    {"name": "Kit de Pintura em Tela", "age_min": 13, "age_max": 15, "gender": "feminino", "price": 95.0, "style": "criativo", "image": "🖼️", "description": "4 telas, tintas acrílicas, pincéis e cavalete de mesa"},

    # ===== ADOLESCENTES MAIS VELHOS (16-18 anos) =====
    {"name": "Smartwatch", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 400.0, "style": "tecnológico", "image": "⌚", "description": "Relógio inteligente com monitor cardíaco e GPS"},
    {"name": "Curso Online de Programação", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 200.0, "style": "educativo", "image": "💻", "description": "Acesso a plataforma de cursos de tecnologia por 1 ano"},
    {"name": "Perfume Importado", "age_min": 16, "age_max": 18, "gender": "feminino", "price": 250.0, "style": "criativo", "image": "🌸", "description": "Perfume floral fresco em frasco elegante"},
    {"name": "Kit Churrasco Gourmet", "age_min": 16, "age_max": 18, "gender": "masculino", "price": 180.0, "style": "criativo", "image": "🥩", "description": "Kit com facas, espetos e tábua de madeira nobre"},
    {"name": "Kindle", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 450.0, "style": "educativo", "image": "📱", "description": "Leitor digital com luz embutida e 8GB de armazenamento"},
    {"name": "Mala de Viagem", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 320.0, "style": "esportivo", "image": "🧳", "description": "Mala de bordo resistente com rodinhas 360°"},
    {"name": "Caixa de Som Portátil JBL", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 350.0, "style": "tecnológico", "image": "🔈", "description": "Caixa de som à prova d'água com 12h de bateria"},
    {"name": "Kit de Aquarela Profissional", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 180.0, "style": "criativo", "image": "🎨", "description": "Estojo com 48 cores, pincéis e bloco de papel"},
    {"name": "Halteres Ajustáveis", "age_min": 16, "age_max": 18, "gender": "masculino", "price": 280.0, "style": "esportivo", "image": "🏋️", "description": "Par de halteres ajustáveis de 5kg a 25kg"},
    {"name": "Tênis Nike Air Max", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 600.0, "style": "esportivo", "image": "👟", "description": "Tênis estiloso e confortável para o dia a dia"},
    {"name": "Ring Light Profissional", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 150.0, "style": "tecnológico", "image": "💡", "description": "Ring light 26cm com tripé e suporte para celular"},
    {"name": "Mochila Notebook Impermeável", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 180.0, "style": "criativo", "image": "🎒", "description": "Mochila anti-furto com porta USB e compartimento acolchoado"},
    {"name": "Fone AirPods", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 900.0, "style": "tecnológico", "image": "🎧", "description": "Fones sem fio com cancelamento de ruído ativo"},
    {"name": "Câmera GoPro", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 1500.0, "style": "tecnológico", "image": "📹", "description": "Câmera de ação 4K à prova d'água com acessórios"},
    {"name": "Prancha de Stand Up Paddle", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 1200.0, "style": "esportivo", "image": "🏄", "description": "Prancha inflável com remo e bomba de ar"},
    {"name": "Perfume Masculino Importado", "age_min": 16, "age_max": 18, "gender": "masculino", "price": 300.0, "style": "criativo", "image": "🧔", "description": "Perfume amadeirado em frasco premium"},
    {"name": "Cadeira Gamer", "age_min": 16, "age_max": 18, "gender": "masculino", "price": 800.0, "style": "tecnológico", "image": "🪑", "description": "Cadeira ergonômica com apoio lombar e reclinável"},
    {"name": "Kit de Lettering", "age_min": 16, "age_max": 18, "gender": "feminino", "price": 90.0, "style": "criativo", "image": "✒️", "description": "Canetas brush, guias e papel especial para caligrafia"},
    {"name": "Assinatura Spotify Premium", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 220.0, "style": "tecnológico", "image": "🎵", "description": "12 meses de música ilimitada sem anúncios"},
    {"name": "Bolsa Transversal Estilosa", "age_min": 16, "age_max": 18, "gender": "feminino", "price": 150.0, "style": "criativo", "image": "👜", "description": "Bolsa compacta em couro sintético com alça ajustável"},
    {"name": "Kit de Café Gourmet", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 120.0, "style": "criativo", "image": "☕", "description": "Grãos especiais, prensa francesa e caneca térmica"},
    {"name": "Corda de Pular Profissional", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 60.0, "style": "esportivo", "image": "🏃", "description": "Corda speed com rolamentos e contador digital"},
    {"name": "Livro Box Senhor dos Anéis", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 150.0, "style": "educativo", "image": "📚", "description": "Trilogia completa em edição especial com mapas"},
    {"name": "Jogo de Tabuleiro War", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 130.0, "style": "educativo", "image": "🗺️", "description": "Jogo de estratégia e conquista de territórios"},
    {"name": "Pochete Esportiva", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 70.0, "style": "esportivo", "image": "🏃", "description": "Pochete slim para corrida com porta celular"},
    {"name": "Teclado Musical 61 Teclas", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 350.0, "style": "criativo", "image": "🎹", "description": "Teclado eletrônico com 200 timbres e conexão MIDI"},
    {"name": "Power Bank 20000mAh", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 120.0, "style": "tecnológico", "image": "🔋", "description": "Carregador portátil com 3 saídas e carga rápida"},
    {"name": "Óculos de Sol Polarizado", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 180.0, "style": "criativo", "image": "🕶️", "description": "Óculos com proteção UV400 e design moderno"},
    {"name": "Patins Inline Profissional", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 400.0, "style": "esportivo", "image": "⛸️", "description": "Patins inline com rodas de alta velocidade e freio"},
    {"name": "Curso de Fotografia Online", "age_min": 16, "age_max": 18, "gender": "unissex", "price": 150.0, "style": "educativo", "image": "📷", "description": "Curso completo de composição, luz e edição de fotos"},
]


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)


@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.get_json()

    age = int(data.get('age', 0))
    gender = data.get('gender', 'unissex')
    price_max = float(data.get('price_max', 9999))
    style = data.get('style', 'todos')

    results = []
    for gift in GIFTS:
        # Filtro por idade
        if not (gift['age_min'] <= age <= gift['age_max']):
            continue

        # Filtro por gênero
        if gender != 'unissex':
            if gift['gender'] != 'unissex' and gift['gender'] != gender:
                continue

        # Filtro por preço
        if gift['price'] > price_max:
            continue

        # Filtro por estilo
        if style != 'todos' and gift['style'] != style:
            continue

        results.append(gift)

    # Ordenar por relevância (preço mais próximo do máximo primeiro)
    results.sort(key=lambda x: x['price'], reverse=True)

    return jsonify({'recommendations': results})


@app.route('/api/styles', methods=['GET'])
def get_styles():
    styles = list(set(gift['style'] for gift in GIFTS))
    styles.sort()
    return jsonify({'styles': styles})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
