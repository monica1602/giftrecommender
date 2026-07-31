// Elementos do DOM
const filterForm = document.getElementById('filter-form');
const btnClear = document.getElementById('btn-clear');
const loadingEl = document.getElementById('loading');
const resultsSection = document.getElementById('results-section');
const resultsGrid = document.getElementById('results-grid');
const resultsCount = document.getElementById('results-count');
const emptyState = document.getElementById('empty-state');

// Event Listeners
filterForm.addEventListener('submit', handleSearch);
btnClear.addEventListener('click', handleClear);

// Buscar presentes
async function handleSearch(e) {
    e.preventDefault();

    const age = document.getElementById('age').value;
    const gender = document.getElementById('gender').value;
    const priceMax = document.getElementById('price_max').value;
    const style = document.getElementById('style').value;

    // Validação
    if (!age || !gender || !priceMax || !style) {
        showNotification('Por favor, preencha todos os campos!', 'error');
        return;
    }

    if (age < 0 || age > 18) {
        showNotification('A idade deve ser entre 0 e 18 anos!', 'error');
        return;
    }

    // Mostrar loading
    showLoading();

    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                age: parseInt(age),
                gender: gender,
                price_max: parseFloat(priceMax),
                style: style
            })
        });

        const data = await response.json();

        // Pequeno delay para melhor UX
        setTimeout(() => {
            hideLoading();
            displayResults(data.recommendations);
        }, 500);

    } catch (error) {
        hideLoading();
        showNotification('Erro ao buscar recomendações. Tente novamente!', 'error');
        console.error('Erro:', error);
    }
}

// Exibir resultados
function displayResults(gifts) {
    resultsGrid.innerHTML = '';

    if (gifts.length === 0) {
        resultsSection.classList.add('hidden');
        emptyState.classList.remove('hidden');
        return;
    }

    emptyState.classList.add('hidden');
    resultsSection.classList.remove('hidden');

    resultsCount.textContent = `${gifts.length} presente${gifts.length > 1 ? 's' : ''} encontrado${gifts.length > 1 ? 's' : ''}`;

    gifts.forEach((gift, index) => {
        const card = createGiftCard(gift, index);
        resultsGrid.appendChild(card);
    });
}

// Criar card de presente
function createGiftCard(gift, index) {
    const card = document.createElement('div');
    card.className = 'gift-card';
    card.style.animationDelay = `${index * 0.05}s`;

    const styleLabel = getStyleLabel(gift.style);
    const genderLabel = getGenderLabel(gift.gender);

    card.innerHTML = `
        <div class="gift-card-icon">${gift.image}</div>
        <h3 class="gift-card-name">${gift.name}</h3>
        <p class="gift-card-description">${gift.description}</p>
        <div class="gift-card-details">
            <span class="gift-card-price">R$ ${gift.price.toFixed(2)}</span>
            <div class="gift-card-tags">
                <span class="tag tag-style">${styleLabel}</span>
                <span class="tag tag-gender">${genderLabel}</span>
            </div>
        </div>
    `;

    return card;
}

// Labels de estilo
function getStyleLabel(style) {
    const labels = {
        'educativo': '📚 Educativo',
        'criativo': '🎨 Criativo',
        'esportivo': '⚽ Esportivo',
        'tecnológico': '💻 Tecnológico'
    };
    return labels[style] || style;
}

// Labels de gênero
function getGenderLabel(gender) {
    const labels = {
        'masculino': '♂️ Masculino',
        'feminino': '♀️ Feminino',
        'unissex': '⚧️ Unissex'
    };
    return labels[gender] || gender;
}

// Limpar formulário
function handleClear() {
    filterForm.reset();
    resultsSection.classList.add('hidden');
    emptyState.classList.add('hidden');
    resultsGrid.innerHTML = '';
}

// Mostrar/esconder loading
function showLoading() {
    loadingEl.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    emptyState.classList.add('hidden');
}

function hideLoading() {
    loadingEl.classList.add('hidden');
}

// Notificações
function showNotification(message, type) {
    // Remove notificação anterior se existir
    const existing = document.querySelector('.notification');
    if (existing) existing.remove();

    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span>${type === 'error' ? '⚠️' : '✅'} ${message}</span>
    `;

    // Estilos inline para notificação
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '15px 25px',
        borderRadius: '12px',
        background: type === 'error' ? '#ff6b6b' : '#51cf66',
        color: '#fff',
        fontFamily: 'Poppins, sans-serif',
        fontWeight: '500',
        fontSize: '0.95rem',
        boxShadow: '0 5px 20px rgba(0,0,0,0.2)',
        zIndex: '9999',
        animation: 'fadeIn 0.3s ease',
        cursor: 'pointer'
    });

    document.body.appendChild(notification);

    notification.addEventListener('click', () => notification.remove());

    // Auto-remover após 4 segundos
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.opacity = '0';
            notification.style.transform = 'translateY(-10px)';
            notification.style.transition = 'all 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        }
    }, 4000);
}
