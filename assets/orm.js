(function () {
  "use strict";
  var form = document.getElementById("tool"), $ = function (id) { return document.getElementById(id); };
  var PLATES = { kg: [25, 20, 15, 10, 5, 2.5, 1.25], lb: [45, 35, 25, 10, 5, 2.5] };
  var BARS = { kg: [[20, "20 kg bar"], [15, "15 kg bar"], [10, "10 kg bar"], [0, "No bar"]], lb: [[45, "45 lb bar"], [35, "35 lb bar"], [15, "15 lb bar"], [0, "No bar"]] };
  var unit = "kg";
  function number(v) { return String(Math.round(v * 100) / 100); }
  function fillBars() { $("bar").innerHTML = BARS[unit].map(function (b) { return '<option value="' + b[0] + '">' + b[1] + "</option>"; }).join(""); }
  function field(id) { return parseFloat(String($(id).value).replace(",", ".")); }
  function setLine(name, reps, weight, bar) {
    var p = bar > 0 ? Vortu.plates(weight, bar, PLATES[unit]) : null;
    return "<tr><td>" + name + "</td><td>" + reps + "</td><td><b>" + number(weight) + " " + unit + "</b></td><td>" +
      (bar > 0 ? (p === null ? "—" : p.length ? p.map(number).join(" + ") : "Empty bar") : "—") + "</td></tr>";
  }
  function update() {
    var chosen = form.elements.unit.value;
    if (chosen !== unit) {
      var w = field("weight"), k = chosen === "lb" ? 2.20462 : 1 / 2.20462;
      unit = chosen; fillBars();
      if (w > 0) $("weight").value = number(Vortu.roundTo(w * k, chosen === "lb" ? 5 : 2.5));
    }
    var weight = field("weight"), reps = field("reps"), out = $("out");
    if (!(weight > 0) || !(reps >= 1 && reps <= 12)) { out.hidden = true; return; }
    out.hidden = false;
    var max = Vortu.oneRepMax(weight, reps), bar = parseFloat($("bar").value), step = bar > 0 ? (unit === "kg" ? 2.5 : 5) : (unit === "kg" ? 1 : 2.5);
    $("max").textContent = number(Math.round(max)) + " " + unit;
    var other = Vortu.brzycki(weight, reps);
    $("range").textContent = reps === 1 ? "You did one rep, so this is your real max." :
      "Epley formula. Brzycki gives " + Math.round(other) + " " + unit + ". " + (reps > 8 ? "With more than 8 reps the guess gets rough; a heavier set of 3 to 6 is more exact." : "");
    $("table").innerHTML = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15].map(function (r) {
      var w = Vortu.weightFor(max, r);
      return "<tr><td>" + r + "</td><td><b>" + number(Vortu.roundTo(w, step)) + " " + unit + "</b></td><td>" + Math.round(w / max * 100) + " %</td></tr>";
    }).join("");
    var sets = parseInt($("sets").value, 10), target = parseInt($("target").value, 10), spare = parseInt($("spare").value, 10);
    var work = Math.max(bar, Vortu.roundTo(Vortu.weightFor(max, target + spare), step));
    $("plan").innerHTML = Vortu.warmUp(work, bar, step).map(function (s) { return setLine("Warm-up", s.reps, s.weight, bar); }).join("") +
      Array.apply(null, Array(sets)).map(function (_, i) { return setLine("Set " + (i + 1), target, work, bar); }).join("");
  }
  fillBars();
  form.addEventListener("input", update);
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  update();
})();
