# 🎁 Presente Perfeito - Recomendador de Presentes

Encontre o presente ideal para crianças e adolescentes de 0 a 18 anos!

## 🌐 Acesse o Site

🔗 **[https://giftrecommender.onrender.com](https://giftrecommender.onrender.com)**

## 📋 Sobre o Projeto

O **Presente Perfeito** é um site de recomendação de presentes para crianças e adolescentes. O usuário preenche um formulário com as características da criança e recebe sugestões personalizadas de presentes.

## 🎯 Como Funciona

1. Informe a **idade** da criança (0 a 18 anos)
2. Selecione o **sexo** (masculino, feminino ou tanto faz)
3. Defina o **preço máximo** que deseja gastar
4. Escolha o **estilo** do presente:
   - 📚 Educativo
   - 🎨 Criativo
   - ⚽ Esportivo
   - 💻 Tecnológico
5. Clique em **Buscar Presentes** e veja as recomendações!

## 🗂️ Base de Dados

O site conta com **130 opções de presentes** distribuídos em 6 faixas etárias:

| Faixa Etária | Quantidade |
|---|---|
| 0-2 anos (bebês) | 15 presentes |
| 3-5 anos | 20 presentes |
| 6-9 anos | 25 presentes |
| 10-12 anos | 25 presentes |
| 13-15 anos | 25 presentes |
| 16-18 anos | 20 presentes |

## 🛠️ Tecnologias Utilizadas

- **Backend:** Python + Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **Deploy:** Render
- **Servidor:** Gunicorn

## 📁 Estrutura do Projeto

```
gift_recommender/
├── app.py              # Backend Flask com API e base de dados
├── requirements.txt    # Dependências Python
├── render.yaml         # Configuração do Render
├── Procfile            # Comando de inicialização
├── .gitignore          # Arquivos ignorados pelo Git
└── static/
    ├── index.html      # Página principal
    ├── styles.css      # Estilos (design responsivo)
    └── app.js          # Lógica do frontend
```

## 🚀 Como Rodar Localmente

```bash
# Clone o repositório
git clone https://github.com/monica1602/giftrecommender.git
cd giftrecommender

# Instale as dependências
pip install -r requirements.txt

# Execute o servidor
python app.py
```

Acesse `http://localhost:5000` no navegador.

## 📡 API

### POST /api/recommend

Retorna presentes filtrados.

**Body (JSON):**
```json
{
  "age": 10,
  "gender": "unissex",
  "price_max": 200,
  "style": "todos"
}
```

**Resposta:**
```json
{
  "recommendations": [
    {
      "name": "Nome do Presente",
      "price": 150.0,
      "style": "educativo",
      "gender": "unissex",
      "image": "🎁",
      "description": "Descrição do presente"
    }
  ]
}
```

## 👩‍💻 Autora

Feito por **Monica** com ❤️
