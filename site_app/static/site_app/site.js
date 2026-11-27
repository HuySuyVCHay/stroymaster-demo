(function () {
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.getElementById("nav-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        menu.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  document.querySelectorAll(".compare").forEach(function (box) {
    var range = box.querySelector("input");
    var update = function () { box.style.setProperty("--pos", range.value + "%"); };
    range.addEventListener("input", update);
    update();
  });

  var calc = document.getElementById("calc");
  if (!calc) return;

  var rates = {
    cosmetic: { name: "косметический ремонт", price: 180000, perWeek: 25, minWeeks: 1 },
    capital: { name: "капитальный ремонт", price: 420000, perWeek: 10, minWeeks: 3 },
    design: { name: "ремонт с дизайн-проектом", price: 650000, perWeek: 8, minWeeks: 4 }
  };
  var area = document.getElementById("calc-area");
  var areaOut = document.getElementById("calc-area-out");
  var priceOut = document.getElementById("calc-price");
  var noteOut = document.getElementById("calc-note");
  var apply = document.getElementById("calc-apply");
  var summary = "";

  var mln = function (value) {
    return (value / 1000000).toLocaleString("ru-RU", { maximumFractionDigits: 1 });
  };

  var render = function () {
    var type = rates[calc.querySelector("input[name='calc-type']:checked").value];
    var m2 = Number(area.value);
    var low = m2 * type.price * 0.9;
    var high = m2 * type.price * 1.1;
    var weeks = Math.max(type.minWeeks, Math.round(m2 / type.perWeek));
    var price = mln(low) + "–" + mln(high) + " млн сум";
    areaOut.textContent = m2 + " м²";
    priceOut.textContent = price;
    noteOut.textContent = "Срок около " + weeks + "–" + (weeks + 2) + " недель. Точную цену назовём после замера.";
    summary = "Расчёт на сайте: " + m2 + " м², " + type.name + ", " + price + ".";
  };

  calc.addEventListener("input", render);
  calc.addEventListener("submit", function (e) { e.preventDefault(); });
  apply.addEventListener("click", function () {
    var message = document.getElementById("id_message");
    if (message && message.value.indexOf("Расчёт на сайте") === -1) {
      message.value = (summary + " " + message.value).trim();
    }
    setTimeout(function () {
      var name = document.getElementById("id_name");
      if (name) name.focus({ preventScroll: true });
    }, 400);
  });
  render();
})();
