/* PT Ratu Bumi Sejahtera — scripts utama */
(function () {
  "use strict";

  var WA_NUMBER = "6285697214864";

  // Tahun otomatis di footer
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Bayangan header saat scroll
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Menu mobile
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("mainNav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Animasi muncul saat masuk viewport
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("visible");
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("visible"); });
  }

  // Formulir kontak -> tersusun sebagai pesan WhatsApp
  var form = document.getElementById("waForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var nama = (document.getElementById("fNama") || {}).value || "";
      var layanan = (document.getElementById("fLayanan") || {}).value || "";
      var pesan = (document.getElementById("fPesan") || {}).value || "";
      var lines = ["Halo PT Ratu Bumi Sejahtera, saya ingin meminta informasi/penawaran."];
      if (nama.trim()) lines.push("Nama: " + nama.trim());
      if (layanan) lines.push("Layanan yang diminati: " + layanan);
      if (pesan.trim()) lines.push("Kebutuhan: " + pesan.trim());
      var url = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
    });
  }
})();
