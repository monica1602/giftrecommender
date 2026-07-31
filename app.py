from flask import Flask, jsonify, request, send_from_directory
import os

app = Flask(__name__, static_folder='static')

# Base de dados de presentes
GIFTS = [
    # Bebês (0-2 anos)
    {"name": "Mordedor de Silicone", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 25.0, "style": "educativo", "image": "🦷", "description": "Mordedor seguro e colorido para aliviar a gengiva"},
    {"name": "Tapete de Atividades", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 120.0, "style": "educativo", "image": "🎪", "description": "Tapete colorido com brinquedos pendurados para estimulação sensorial"},
    {"name": "Boneca de Pano", "age_min": 0, "age_max": 2, "gender": "feminino", "price": 45.0, "style": "criativo", "image": "🧸", "description": "Boneca macia e segura para os primeiros abraços"},
    {"name": "Carrinho de Empurrar", "age_min": 0, "age_max": 2, "gender": "masculino", "price": 60.0, "style": "esportivo", "image": "🚗", "description": "Carrinho colorido para incentivar os primeiros passos"},
    {"name": "Livro de Banho", "age_min": 0, "age_max": 2, "gender": "unissex", "price": 20.0, "style": "educativo", "image": "📖", "description": "Livro impermeável com figuras coloridas para o banho"},

    # Crianças pequenas (3-5 anos)
    {"name": "Massinha de Modelar", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 35.0, "style": "criativo", "image": "🎨", "description": "Kit com 12 cores para soltar a imaginação"},
    {"name": "Quebra-Cabeça 30 peças", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 40.0, "style": "educativo", "image": "🧩", "description": "Quebra-cabeça com temas de animais"},
    {"name": "Boneca Princesa", "age_min": 3, "age_max": 5, "gender": "feminino", "price": 80.0, "style": "criativo", "image": "👸", "description": "Boneca com vestido de princesa e acessórios"},
    {"name": "Pista de Carrinhos", "age_min": 3, "age_max": 5, "gender": "masculino", "price": 95.0, "style": "esportivo", "image": "🏎️", "description": "Pista com loopings e 2 carrinhos inclusos"},
    {"name": "Kit de Pintura", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 55.0, "style": "criativo", "image": "🖌️", "description": "Cavalete com tintas, pincéis e aventais"},
    {"name": "Triciclo", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "🚲", "description": "Triciclo resistente com cestinha frontal"},
    {"name": "Jogo da Memória", "age_min": 3, "age_max": 5, "gender": "unissex", "price": 30.0, "style": "educativo", "image": "🃏", "description": "Jogo da memória com figuras de frutas e animais"},

    # Crianças (6-9 anos)
    {"name": "LEGO Classic 500 peças", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 200.0, "style": "criativo", "image": "🧱", "description": "Caixa criativa com 500 peças coloridas"},
    {"name": "Jogo de Tabuleiro Detetive", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 85.0, "style": "educativo", "image": "🎲", "description": "Jogo de investigação para toda a família"},
    {"name": "Bola de Futebol Oficial", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 70.0, "style": "esportivo", "image": "⚽", "description": "Bola tamanho 4, ideal para crianças"},
    {"name": "Kit de Ciências", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 110.0, "style": "educativo", "image": "🔬", "description": "Kit com 30 experiências científicas seguras"},
    {"name": "Patins Infantil", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 150.0, "style": "esportivo", "image": "⛸️", "description": "Patins ajustáveis com equipamento de proteção"},
    {"name": "Kit de Bijuteria", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 65.0, "style": "criativo", "image": "💎", "description": "Kit para criar pulseiras e colares personalizados"},
    {"name": "Nerf Blaster", "age_min": 6, "age_max": 9, "gender": "masculino", "price": 120.0, "style": "esportivo", "image": "🔫", "description": "Lançador de dardos de espuma com 20 dardos"},
    {"name": "Diário Secreto", "age_min": 6, "age_max": 9, "gender": "feminino", "price": 45.0, "style": "criativo", "image": "📓", "description": "Diário com cadeado, canetas coloridas e adesivos"},
    {"name": "Drone Mini", "age_min": 6, "age_max": 9, "gender": "unissex", "price": 250.0, "style": "tecnológico", "image": "🚁", "description": "Mini drone fácil de pilotar com proteção nas hélices"},

    # Pré-adolescentes (10-12 anos)
    {"name": "Fone de Ouvido Bluetooth", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 150.0, "style": "tecnológico", "image": "🎧", "description": "Fone sem fio com cores vibrantes e boa qualidade de som"},
    {"name": "Jogo de Xadrez Profissional", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 90.0, "style": "educativo", "image": "♟️", "description": "Tabuleiro de madeira com peças esculpidas"},
    {"name": "Skate Iniciante", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 180.0, "style": "esportivo", "image": "🛹", "description": "Skate completo com design moderno para iniciantes"},
    {"name": "Kit de Robótica", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 220.0, "style": "tecnológico", "image": "🤖", "description": "Kit para montar e programar um robô básico"},
    {"name": "Câmera Instantânea", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 280.0, "style": "criativo", "image": "📸", "description": "Câmera que imprime fotos na hora com 10 filmes"},
    {"name": "Kit de Maquiagem Infantil", "age_min": 10, "age_max": 12, "gender": "feminino", "price": 75.0, "style": "criativo", "image": "💄", "description": "Kit de maquiagem seguro e lavável com necessaire"},
    {"name": "Tênis de Corrida", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 200.0, "style": "esportivo", "image": "👟", "description": "Tênis leve e confortável para prática esportiva"},
    {"name": "Livro Harry Potter Box", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 250.0, "style": "educativo", "image": "📚", "description": "Coleção completa dos 7 livros em caixa especial"},
    {"name": "Tablet de Desenho Digital", "age_min": 10, "age_max": 12, "gender": "unissex", "price": 300.0, "style": "tecnológico", "image": "✏️", "description": "Mesa digitalizadora para desenho no computador"},

    # Adolescentes (13-15 anos)
    {"name": "Echo Dot", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 250.0, "style": "tecnológico", "image": "🔊", "description": "Caixa de som inteligente com assistente de voz"},
    {"name": "Mochila Escolar Estilosa", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 160.0, "style": "criativo", "image": "🎒", "description": "Mochila resistente com compartimento para notebook"},
    {"name": "Kit de Astronomia", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 350.0, "style": "educativo", "image": "🔭", "description": "Telescópio iniciante com mapa estelar"},
    {"name": "Controle de Videogame", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 280.0, "style": "tecnológico", "image": "🎮", "description": "Controle sem fio compatível com PC e console"},
    {"name": "Tênis de Basquete", "age_min": 13, "age_max": 15, "gender": "masculino", "price": 350.0, "style": "esportivo", "image": "🏀", "description": "Tênis de alta performance para quadra"},
    {"name": "Kit de Skincare", "age_min": 13, "age_max": 15, "gender": "feminino", "price": 120.0, "style": "criativo", "image": "🧴", "description": "Kit de cuidados com a pele para adolescentes"},
    {"name": "Luminária LED RGB", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 90.0, "style": "tecnológico", "image": "💡", "description": "Fita LED com controle remoto para decorar o quarto"},
    {"name": "Violão Acústico", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 300.0, "style": "criativo", "image": "🎸", "description": "Violão tamanho adulto para iniciantes com capa"},
    {"name": "Bicicleta Aro 26", "age_min": 13, "age_max": 15, "gender": "unissex", "price": 800.0, "style": "esportivo", "image": "🚴", "description": "Bicicleta mountain bike com 21 marchas"},

    # Adolescentes mais velhos (16-18 anos)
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
