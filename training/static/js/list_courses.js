const PER_PAGE = 6;
let currentPage = 1;

const grid       = document.getElementById('grid');
const pagination = document.getElementById('pagination');

function renderPagination(totalItems) {
  const total = Math.ceil(totalItems / PER_PAGE);
  pagination.innerHTML = '';

  const prev = document.createElement('button');
  prev.className = 'page-btn arrow';
  prev.innerHTML = '&#8592;';
  prev.disabled = currentPage === 1;
  prev.onclick = () => goToPage(currentPage - 1);
  pagination.appendChild(prev);

  for (let i = 1; i <= total; i++) {
    const btn = document.createElement('button');
    btn.className = 'page-btn' + (i === currentPage ? ' active' : '');
    btn.textContent = i;
    btn.onclick = () => { if (i !== currentPage) goToPage(i); };
    pagination.appendChild(btn);
  }

  const next = document.createElement('button');
  next.className = 'page-btn arrow';
  next.innerHTML = '&#8594;';
  next.disabled = currentPage === total;
  next.onclick = () => goToPage(currentPage + 1);
  pagination.appendChild(next);
}

// Chame esta função após renderizar os cards no DOM
// passando o total de itens filtrados/retornados pela sua API
function goToPage(page) {
  currentPage = page;
  // Chame aqui sua função de busca/renderização com a nova página
  // Exemplo: loadCourses(currentPage);
}
