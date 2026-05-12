// ============ API endpoint ============
// При локальной разработке backend поднимается на :8000 (см. backend/main.py)
const API = window.location.hostname === 'localhost'
  ? 'http://localhost:8000'
  : '/api';

// ============ Fallback-данные (если backend недоступен) ============
const FALLBACK = [
  {id:'a1', price:5_900_000, rooms:2, area:54, floor:7, floors:16, district:'мкр. 30', source:'Avito',      title:'2-к квартира, пр. Ленина'},
  {id:'a2', price:4_200_000, rooms:1, area:38, floor:12,floors:16, district:'мкр. 32', source:'Циан',       title:'1-к квартира, ул. Университетская'},
  {id:'a3', price:8_750_000, rooms:3, area:78, floor:4, floors:9,  district:'Центр',   source:'Домклик',    title:'3-к квартира, ул. Мира'},
  {id:'a4', price:3_100_000, rooms:'studio', area:24, floor:5, floors:17, district:'мкр. 35', source:'Яндекс', title:'Студия, ул. Югорская'},
  {id:'a5', price:6_400_000, rooms:2, area:58, floor:10,floors:18, district:'Энергетиков', source:'Avito',  title:'2-к квартира, пр. Набережный'},
  {id:'a6', price:9_200_000, rooms:3, area:85, floor:2, floors:5,  district:'Центр',   source:'Циан',       title:'3-к квартира, ул. Гагарина'},
  {id:'a7', price:4_800_000, rooms:1, area:42, floor:8, floors:10, district:'мкр. 23', source:'Домклик',    title:'1-к квартира, ул. Маяковского'},
  {id:'a8', price:7_100_000, rooms:2, area:62, floor:14,floors:16, district:'мкр. 31', source:'Яндекс',     title:'2-к квартира, ул. Быстринская'},
  {id:'a9', price:2_800_000, rooms:'studio', area:22, floor:3, floors:9, district:'мкр. 25', source:'Avito', title:'Студия, ул. Профсоюзов'},
];

let state = { items: [], filter: 'all', shown: 6 };

// ============ загрузка ============
async function loadListings(){
  try {
    const r = await fetch(`${API}/listings`, { signal: AbortSignal.timeout(2500) });
    if (!r.ok) throw new Error('bad status');
    state.items = await r.json();
  } catch {
    state.items = FALLBACK;
  }
  render();
}

// ============ рендер ============
function fmtPrice(n){ return new Intl.NumberFormat('ru-RU').format(n) + ' ₽'; }
function fmtRooms(r){ return r === 'studio' ? 'Студия' : `${r}-комн.`; }

function render(){
  const box = document.getElementById('listings');
  const filtered = state.items.filter(x =>
    state.filter === 'all' ? true : String(x.rooms) === state.filter
  );
  const slice = filtered.slice(0, state.shown);

  box.innerHTML = slice.map(x => `
    <article class="card reveal">
      <div class="card-img">
        ${x.floor}/${x.floors}
        <span class="card-src">${x.source}</span>
      </div>
      <div class="card-body">
        <div class="card-price">${fmtPrice(x.price)}</div>
        <div class="card-title">${x.title} · ${x.district}</div>
        <div class="card-meta">
          <span><b>${fmtRooms(x.rooms)}</b></span>
          <span><b>${x.area}</b> м²</span>
          <span><b>${x.floor}</b>/${x.floors} эт.</span>
        </div>
      </div>
    </article>
  `).join('');

  document.getElementById('loadMore').style.display =
    slice.length < filtered.length ? 'inline-flex' : 'none';

  observeReveal();
}

// ============ фильтры ============
document.querySelectorAll('.chip').forEach(chip => {
  chip.addEventListener('click', () => {
    document.querySelectorAll('.chip').forEach(c => c.classList.remove('is-active'));
    chip.classList.add('is-active');
    state.filter = chip.dataset.filter;
    state.shown = 6;
    render();
  });
});

document.getElementById('loadMore').addEventListener('click', () => {
  state.shown += 6;
  render();
});

// ============ форма заявки ============
document.getElementById('leadForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  const btn = e.target.querySelector('button');
  btn.textContent = 'Отправляем...';
  try {
    await fetch(`${API}/lead`, {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify(Object.fromEntries(fd))
    });
  } catch {}
  btn.textContent = 'Спасибо! Перезвоним';
  e.target.reset();
  setTimeout(() => btn.textContent = 'Отправить', 3000);
});

// ============ появление на скролле ============
function observeReveal(){
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => en.isIntersecting && en.target.classList.add('in'));
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal:not(.in)').forEach(el => io.observe(el));
}

// поднимаем все секции в reveal
document.querySelectorAll('.feature, .steps li, .section-title, .hero-inner > *')
  .forEach(el => el.classList.add('reveal'));

loadListings();
observeReveal();
