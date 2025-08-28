async function fetchPayments(){
  const res = await fetch('/api/payments');
  let data = await res.json();
  const q = document.getElementById('q').value.trim().toLowerCase();
  const method = document.getElementById('method').value;
  const sort = document.getElementById('sort').value;

  data = data.filter(x => {
    const inQ = !q || (x.username?.toLowerCase().includes(q) || x.content?.toLowerCase().includes(q));
    const inM = !method || (x.method === method);
    return inQ && inM;
  });

  data.sort((a,b)=>{
    if (sort === 'date_desc') return (b.date || '').localeCompare(a.date || '');
    if (sort === 'date_asc') return (a.date || '').localeCompare(b.date || '');
    return 0;
  });

  const list = document.getElementById('list');
  list.innerHTML = '';
  data.forEach(r => {
    const d = document.createElement('div');
    d.className = 'card';
    d.innerHTML = `<div class="u">${r.username || 'مستخدم'}</div>
                   <div class="m">الطريقة: ${r.method || 'غير محدد'} — <span>${r.date || ''}</span></div>
                   <div class="c">${(r.content || '').replaceAll('<','&lt;')}</div>`;
    list.appendChild(d);
  });
  document.getElementById('count').textContent = 'نتائج: ' + data.length;
}

document.getElementById('refresh').addEventListener('click', fetchPayments);
document.getElementById('q').addEventListener('input', fetchPayments);
document.getElementById('method').addEventListener('change', fetchPayments);
document.getElementById('sort').addEventListener('change', fetchPayments);
window.addEventListener('load', fetchPayments);
