(function () {
  "use strict";
  var data = JSON.parse(document.getElementById("data").textContent), rows = document.getElementById("rows"), bars = document.getElementById("bars"), help = document.getElementById("help");
  var TEXT = { none: "no sets", low: "very little", some: "enough to maintain or start", good: "a good amount", high: "a lot, watch your recovery" };
  var muscles = {}, byName = {};
  data.exercises.forEach(function (e) { muscles[e[0]] = e[1]; byName[e[0].toLowerCase()] = e[0]; });
  function add(name, sets, times, focus) {
    var div = document.createElement("div");
    div.className = "pick";
    div.innerHTML = '<input list="names" aria-label="Exercise" placeholder="Type an exercise" autocomplete="off"><label><input type="number" min="1" max="20" inputmode="numeric" aria-label="Sets each time"><span>sets</span></label><label><input type="number" min="1" max="7" inputmode="numeric" aria-label="Times a week"><span>× a week</span></label><button type="button" aria-label="Remove this exercise">×</button>';
    var f = div.querySelectorAll("input");
    f[0].value = name || ""; f[1].value = sets || 3; f[2].value = times || 1;
    rows.appendChild(div);
    if (focus) f[0].focus();
  }
  function read() {
    return Array.prototype.map.call(rows.children, function (div) {
      var f = div.querySelectorAll("input");
      return { exercise: byName[f[0].value.trim().toLowerCase()], sets: Math.min(20, Math.max(0, parseInt(f[1].value, 10) || 0)), times: Math.min(7, Math.max(0, parseInt(f[2].value, 10) || 0)) };
    }).filter(function (r) { return r.exercise; });
  }
  function update() {
    var list = read(), total = Vortu.weeklySets(list, muscles), low = [];
    bars.innerHTML = data.muscles.map(function (m) {
      var n = total[m] || 0, v = Vortu.verdict(n);
      if (v === "none" || v === "low") low.push(m);
      return '<li><div class="name"><b>' + m + "</b><span>" + (n ? String(n) + (n === 1 ? " set · " : " sets · ") : "") + TEXT[v] + '</span></div><div class="track"><i style="width:' + Math.min(100, n * 4) + '%"></i><u></u></div></li>';
    }).join("");
    help.textContent = !list.length ? "Add your exercises to see the result." : low.length ? "Least trained this week: " + low.join(", ") + "." : "Every muscle gets at least 5 sets a week.";
  }
  document.getElementById("add").addEventListener("click", function () { add("", 3, 1, true); });
  document.getElementById("clear").addEventListener("click", function () { rows.innerHTML = ""; add("", 3, 1, true); update(); });
  document.getElementById("load").addEventListener("change", function (e) {
    var plan = data.plans[e.target.value];
    if (!plan) return;
    rows.innerHTML = "";
    plan.forEach(function (r) { add(r[0], r[1], r[2]); });
    e.target.value = "";
    update();
  });
  rows.addEventListener("input", update);
  rows.addEventListener("click", function (e) { if (e.target.tagName === "BUTTON") { e.target.parentNode.remove(); update(); } });
  // A split page links here with its plan in the address: #three-day-split.
  (data.plans[location.hash.slice(1)] || [["Barbell Bench Press", 4, 1], ["Wide-Grip Lat Pulldown", 4, 1], ["Barbell Back Squat", 4, 1]]).forEach(function (r) { add(r[0], r[1], r[2]); });
  update();
})();
