// Efek header saat scroll
window.addEventListener('scroll', () => {
  document
    .querySelector('header')
    .classList.toggle('scrolled', window.scrollY > 10);
});

document.addEventListener("DOMContentLoaded", () => {
  const nameElement = document.querySelector(".name-heading2");
  nameElement.textContent = "Kharisma Fitriatul Aulia";
});
