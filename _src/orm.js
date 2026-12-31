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
  function show(id, text) { $(id).textContent = text; $(id).hidden = !text; }
  function changeUnit(chosen) {
    var w = field("weight"), bar = $("bar").selectedIndex, k = chosen === "lb" ? 2.20462 : 1 / 2.20462;
    unit = chosen; fillBars();
    // The same place in the list: 15 kg and 35 lb, and "No bar" stays "No bar".
    $("bar").selectedIndex = Math.max(0, bar);
    var step = parseFloat($("bar").value) > 0 ? (chosen === "lb" ? 5 : 2.5) : (chosen === "lb" ? 2.5 : 1);
    if (w > 0) $("weight").value = number(Vortu.roundTo(w * k, step) || w * k);
  }
  function update() {
    if (form.elements.unit.value !== unit) changeUnit(form.elements.unit.value);
    var weight = field("weight"), reps = field("reps"), bar = parseFloat($("bar").value), valid = weight > 0 && reps >= 1 && reps <= 12;
    // Nothing of the last answer may stay on the page: every part is written or hidden each time.
    $("out").hidden = !valid;
    if (!valid) { show("entered", ""); show("heavy", ""); $("plan").innerHTML = $("table").innerHTML = ""; return; }
    var max = Vortu.oneRepMax(weight, reps), step = bar > 0 ? (unit === "kg" ? 2.5 : 5) : (unit === "kg" ? 1 : 2.5);
    var sets = parseInt($("sets").value, 10), target = parseInt($("target").value, 10), spare = parseInt($("spare").value, 10);
    var problem = Vortu.barProblem(weight, max, target, spare, bar);
    $("max").textContent = number(Math.round(max) || max) + " " + unit;
    $("range").textContent = reps === 1 ? "For one rep, we use the weight you entered as your estimated max." :
      "Epley formula. Brzycki gives " + number(Math.round(Vortu.brzycki(weight, reps)) || Vortu.brzycki(weight, reps)) + " " + unit + ". " + (reps > 8 ? "With more than 8 reps the guess gets rough; a heavier set of 3 to 6 is more exact." : "");
    show("entered", problem === "entered" ? "The weight you entered is less than the bar alone. Enter the total weight including the bar, or change the bar selection." : "");
    show("heavy", problem === "bar" ? "The estimated working weight, " + number(Math.round(Vortu.weightFor(max, target + spare) * 10) / 10) + " " + unit + ", is below the weight of this bar. Choose a lighter bar or a different exercise." : "");
    $("weights").hidden = $("most").hidden = problem === "entered";
    $("sets-table").hidden = problem !== "";
    var work = Vortu.workingWeight(max, target, spare, step);
    $("plan").innerHTML = problem ? "" : Vortu.warmUp(work, bar, step).map(function (s) { return setLine("Warm-up", s.reps, s.weight, bar); }).join("") +
      Array.apply(null, Array(sets)).map(function (_, i) { return setLine("Set " + (i + 1), target, work, bar); }).join("");
    $("table").innerHTML = problem === "entered" ? "" : [1, 2, 3, 4, 5, 6, 8, 10, 12, 15].map(function (r) {
      var w = Vortu.weightFor(max, r), under = bar > 0 && w < bar - 1e-9;
      return "<tr><td>" + r + "</td><td>" + (under ? "Less than the bar" : "<b>" + number(Vortu.roundTo(w, step) || w) + " " + unit + "</b>") + "</td><td>" + Math.round(w / max * 100) + " %</td></tr>";
    }).join("");
  }
  fillBars();
  form.addEventListener("input", update);
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  update();
})();
