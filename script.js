// Phone menu
const burger = document.querySelector('.burger'), links = document.getElementById('links');
const menu = open => { links.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
burger.onclick = () => menu(!links.classList.contains('open'));
links.onclick = () => menu(false);
addEventListener('keydown', e => e.key === 'Escape' && menu(false));

// Service cards: the hovered card turns orange; "Roof repair" is lit by default
const cards = [...document.querySelectorAll('.svc')], first = document.querySelector('.svc.on');
const light = c => cards.forEach(x => x.classList.toggle('on', x === c));
if (matchMedia('(hover:hover)').matches) cards.forEach(c => { c.onmouseenter = () => light(c); c.onmouseleave = () => light(first); });

// Video reviews
const dlg = document.getElementById('clip'), box = dlg.querySelector('div');
document.querySelectorAll('button.play').forEach(b => b.onclick = () => {
  box.replaceChildren(Object.assign(document.createElement('video'), { src: b.dataset.video, controls: true, autoplay: true, playsInline: true }));
  dlg.showModal();
});
dlg.querySelector('.close').onclick = () => dlg.close();
dlg.onclick = e => e.target === dlg && dlg.close();
dlg.onclose = () => box.replaceChildren();

// Sample form: checks the fields, sends nothing
const ask = document.getElementById('ask');
ask.onsubmit = e => {
  e.preventDefault();
  ask.reset();
  ask.querySelector('p').textContent = 'The form works. This is a sample, so nothing was sent.';
};
