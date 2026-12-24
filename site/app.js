// 内容已在 HTML 中，脚本只负责筛选、排序和首屏收起
const form = document.getElementById('filter'), list = document.getElementById('repos');
const count = document.getElementById('count'), more = document.getElementById('more'), none = document.getElementById('none');
const rows = [...list.children].map(el => ({ el, ...el.dataset, text: el.textContent.toLowerCase() }));
const FIRST = 40;
let all = false;
function apply() {
  const f = Object.fromEntries(new FormData(form)), words = f.q.toLowerCase().split(/\s+/).filter(Boolean);
  const hit = rows.filter(r => (!f.c || r.c === f.c) && (!f.e || r.e === f.e) && words.every(w => r.text.includes(w)));
  hit.sort((a, b) => f.s === 'p' ? b.p.localeCompare(a.p) || b.s - a.s : b.s - a.s);
  const show = new Set(all || words.length || f.c || f.e ? hit : hit.slice(0, FIRST));
  rows.forEach(r => { r.el.hidden = !show.has(r); });
  list.append(...hit.map(r => r.el));
  list.hidden = none.hidden = false;
  if (hit.length) none.hidden = true; else list.hidden = true;
  more.hidden = show.size === hit.length;
  count.textContent = count.dataset.t.replace('{}', hit.length);
  const q = new URLSearchParams(Object.entries(f).filter(([k, v]) => v && !(k === 's' && v === 's')));
  history.replaceState(null, '', (q.size ? '?' + q : location.pathname) + location.hash);
}
for (const [k, v] of new URLSearchParams(location.search)) if (form.elements[k]) form.elements[k].value = v;
form.hidden = false;
form.addEventListener('input', apply);
form.addEventListener('submit', e => e.preventDefault());
more.addEventListener('click', () => { all = true; apply(); });
apply();
