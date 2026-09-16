const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('.main-nav');

menuButton.addEventListener('click', () => {
  const open = navigation.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(open));
});

navigation.addEventListener('click', () => {
  navigation.classList.remove('open');
  menuButton.setAttribute('aria-expanded', 'false');
});

document.querySelectorAll('[data-slider]').forEach((slider) => {
  const track = slider.querySelector('.promo-track');
  const slides = [...slider.querySelectorAll('.promo-card')];
  const dots = slider.querySelector('.slider-dots');
  let current = 0;

  slides.forEach((_, index) => {
    const dot = document.createElement('i');
    if (index === 0) dot.classList.add('active');
    dots.append(dot);
  });

  const update = () => {
    track.style.transform = `translateX(-${current * 100}%)`;
    [...dots.children].forEach((dot, index) => dot.classList.toggle('active', index === current));
  };

  slider.querySelector('[data-prev]').addEventListener('click', () => { current = (current - 1 + slides.length) % slides.length; update(); });
  slider.querySelector('[data-next]').addEventListener('click', () => { current = (current + 1) % slides.length; update(); });

  let startX = 0;
  track.addEventListener('pointerdown', (event) => { startX = event.clientX; track.setPointerCapture(event.pointerId); });
  track.addEventListener('pointerup', (event) => {
    const delta = event.clientX - startX;
    if (Math.abs(delta) > 45) { current = delta < 0 ? Math.min(current + 1, slides.length - 1) : Math.max(current - 1, 0); update(); }
  });
});

document.querySelector('form').addEventListener('submit', (event) => {
  event.preventDefault();
  event.currentTarget.querySelector('button').textContent = 'ДЯКУЄМО!';
});

const certificateLightbox = document.querySelector('.certificate-lightbox');
const certificateLightboxImage = certificateLightbox.querySelector('img');

document.querySelectorAll('.certificate-item').forEach((button) => {
  button.addEventListener('click', () => {
    const image = button.querySelector('img');
    certificateLightboxImage.src = image.src;
    certificateLightboxImage.alt = image.alt;
    certificateLightbox.showModal();
  });
});

certificateLightbox.querySelector('.certificate-lightbox__close').addEventListener('click', () => certificateLightbox.close());
certificateLightbox.addEventListener('click', (event) => {
  if (event.target === certificateLightbox) certificateLightbox.close();
});