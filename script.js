// Menü linkine tıklanınca mobil menüyü kapat
document.querySelectorAll('#nav a').forEach(function (a) {
  a.addEventListener('click', function () {
    document.getElementById('nav').classList.remove('open');
  });
});
