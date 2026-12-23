(function () {
  "use strict";
  var data = JSON.parse(document.getElementById("data").textContent), form = document.getElementById("tool"), out = document.getElementById("out");
  var LEVEL = { beginner: "Beginner", intermediate: "Intermediate", advanced: "Advanced" };
  var chosen = null;
  function answers() {
    var e = form.elements;
    return { goal: e.goal.value, place: e.place.value, level: e.level.value, days: parseInt(e.days.value, 10) };
  }
  function daysNote(plan, days) {
    if (plan.days < days) return "You have " + days + " days, this plan needs " + plan.days + ". Keep the extra " + (days - plan.days === 1 ? "day" : "days") + " for rest or an easy walk; that is when you recover.";
    if (plan.days > days) return "This plan has " + plan.days + " workouts a week. With " + days + " days, do them in order and carry on where you stopped: a plan week then takes a little longer.";
    return "";
  }
  function exercise(item) {
    var e = data.exercises[item[0]], name = e[1] ? '<a href="../../exercises/' + e[1] + '/">' + e[0] + "</a>" : e[0];
    return '<li><img src="../../assets/ex/' + e[2] + '-s.webp" alt="" width="48" height="48" loading="lazy"><div>' + name + (item[2] ? "<em>" + item[2] + "</em>" : "") + "</div><span>" + item[1] + "</span></li>";
  }
  function render(scroll) {
    var a = answers(), r = Vortu.recommend(a, data.plans), plan = chosen || r.plan, note = daysNote(plan, a.days);
    out.innerHTML = '<img class="cover" src="../../assets/plans/' + plan.id + '.webp" alt="" width="960" height="480">' +
      "<h2>" + plan.name + "</h2><p class=\"soft\">" + LEVEL[plan.level] + " · " + plan.days + " workouts a week · " + plan.weeks + " weeks</p><p>" + plan.summary + "</p>" +
      (note ? '<div class="note"><p>' + note + "</p></div>" : "") +
      "<h2>Week 1</h2>" + plan.week1.map(function (w, i) {
        return '<div class="day"><h3>Workout ' + (i + 1) + ": " + w.name + '</h3><p class="soft small" style="margin:0">' + w.how + "</p><ol>" + w.items.map(exercise).join("") + "</ol></div>";
      }).join("") +
      '<div class="note"><p>' + (plan.weeks > 1 ? "Weeks 2 to " + plan.weeks + " change the exercises. They are in the Vortu app; week 1 is free there too." : "The whole plan is in the Vortu app.") + "</p></div>" +
      (chosen ? '<p><button class="btn quiet" type="button" data-plan="">Back to your best match</button></p>' :
        r.alternatives.length ? '<h2>Also fits</h2><div class="grid">' + r.alternatives.map(function (o) {
          return '<button type="button" class="card" data-plan="' + o.plan.id + '" style="border:0;font:inherit;color:inherit;text-align:left;cursor:pointer"><h3>' + o.plan.name + "</h3><p>" + o.why + " · " + o.plan.days + " a week</p></button>";
        }).join("") + "</div>" : "");
    out.hidden = false;
    if (scroll) out.scrollIntoView();
  }
  form.addEventListener("change", function () { chosen = null; if (!out.hidden) render(false); });
  form.addEventListener("submit", function (e) { e.preventDefault(); chosen = null; render(true); });
  out.addEventListener("click", function (e) {
    var b = e.target.closest("[data-plan]");
    if (!b) return;
    chosen = data.plans.filter(function (p) { return p.id === b.dataset.plan; })[0] || null;
    render(true);
  });
})();
