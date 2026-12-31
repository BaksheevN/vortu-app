// The tools' arithmetic, without the page. Tested by _src/test.js.
var Vortu = (function () {
  "use strict";
  // Epley, the same formula as in the app: weight × (1 + reps / 30); a single rep is the weight itself.
  function oneRepMax(weight, reps) { return reps === 1 ? weight : weight * (1 + reps / 30); }
  function brzycki(weight, reps) { return weight * 36 / (37 - reps); }
  function weightFor(max, reps) { return reps <= 1 ? max : max / (1 + reps / 30); }
  function roundTo(value, step) { return Math.round(value / step + 1e-9) * step; }

  // What stops the working sets: the weight lifted is less than the bar alone ("entered"), or the bar is heavier than the
  // weight the sets need ("bar"). The exact weight is compared, before any rounding, and never raised to the bar's.
  function barProblem(lifted, max, reps, spare, bar) {
    if (!(bar > 0)) return "";
    if (lifted < bar - 1e-9) return "entered";
    return weightFor(max, reps + spare) < bar - 1e-9 ? "bar" : "";
  }

  // The weight for sets of `reps` with `spare` more in the tank, as it can be loaded. Rounding up must not take away the
  // reps asked for; then it goes down. A light weight without a bar never becomes 0.
  function workingWeight(max, reps, spare, step) {
    var goal = weightFor(max, reps + spare), weight = roundTo(goal, step);
    if (weight > weightFor(max, reps) + 1e-9) weight = Math.floor(goal / step + 1e-9) * step;
    return weight > 0 ? weight : Math.round(goal * 100) / 100;
  }

  // Plates for one side of the bar, heaviest first; null when they can't make this weight.
  function plates(total, bar, sizes) {
    var side = (total - bar) / 2, result = [];
    if (side < -1e-9) return null;
    sizes.forEach(function (size) { while (side >= size - 1e-9) { result.push(size); side -= size; } });
    return Math.abs(side) < 1e-6 ? result : null;
  }

  // Warm-up sets on the way to a working weight: the empty bar, then about 50, 70 and 85 %.
  function warmUp(work, bar, step) {
    var sets = [];
    if (bar > 0 && work > bar) sets.push({ weight: bar, reps: 10 });
    [[0.5, 5], [0.7, 3], [0.85, 1]].forEach(function (part) {
      var weight = roundTo(work * part[0], step), last = sets.length ? sets[sets.length - 1].weight : 0;
      if (weight > last && weight < work && weight >= bar) sets.push({ weight: weight, reps: part[1] });
    });
    return sets;
  }

  // The app's plan choice (PlanRecommender.swift), plus two things only the site asks: the number of days, and
  // whether there is gym equipment (interval plans need it, so they are never the first choice at home).
  var LEVELS = ["beginner", "intermediate", "advanced"];
  function closest(plans, kind, level) {
    var want = LEVELS.indexOf(level);
    function rank(plan) { var d = LEVELS.indexOf(plan.level) - want; return d === 0 ? 0 : d < 0 ? -d * 2 - 1 : d * 2; }
    return plans.filter(function (p) { return p.kind === kind; }).sort(function (a, b) { return rank(a) - rank(b) || a.days - b.days; })[0];
  }
  function exact(plans, kind, level) { return plans.filter(function (p) { return p.kind === kind && p.level === level; })[0]; }
  function recommend(answers, plans) {
    var level = answers.level, i = LEVELS.indexOf(level), primary, options;
    var program = closest(plans, "program", level), hiit = closest(plans, "hiit", level), home = closest(plans, "home", level);
    var lower = i > 0 && exact(plans, "program", LEVELS[i - 1]), higher = i < 2 && exact(plans, "program", LEVELS[i + 1]);
    if (answers.place === "home") {
      primary = home;
      options = [[hiit, "Short and intense, needs some gym equipment"], [program, "For days when you can get to a gym"]];
    } else if (answers.goal === "muscle") {
      primary = program;
      // Fewer days than the plan needs: the easier plan that fits is the safe choice. Never a harder one.
      for (var j = i; j >= 0 && primary.days > answers.days; j--) {
        var easier = exact(plans, "program", LEVELS[j]);
        if (easier && easier.days <= answers.days) primary = easier;
      }
      options = primary === program ? [[lower, "Fewer days a week"], [higher, "The next step up"]] : [[program, "More days a week"], [lower, "One step easier"]];
    } else if (answers.goal === "fatLoss") {
      var fat = exact(plans, "fatBurning", level);
      primary = fat && fat.days <= answers.days ? fat : program.days > answers.days ? hiit : program;
      options = fat ? [[program, "Strength first"], [hiit, "Short and intense"]] : [[hiit, "Short and intense"], [program, "Strength first"]];
    } else {
      primary = program.days > answers.days ? hiit : program;
      options = [[hiit, "Short and intense"], [program, "Strength first"], [home, "For days at home"]];
    }
    var seen = [primary], alternatives = [];
    options.forEach(function (o) {
      if (o[0] && seen.indexOf(o[0]) < 0 && alternatives.length < 2) { seen.push(o[0]); alternatives.push({ plan: o[0], why: o[1] }); }
    });
    return { plan: primary, alternatives: alternatives };
  }

  // Weekly sets per muscle: a direct set counts 1, a set where the muscle helps counts one half.
  function weeklySets(rows, muscles) {
    var total = {};
    rows.forEach(function (row) {
      var map = muscles[row.exercise];
      if (!map) return;
      Object.keys(map).forEach(function (m) { total[m] = (total[m] || 0) + map[m] * row.sets * row.times; });
    });
    return total;
  }
  function verdict(sets) { return sets <= 0 ? "none" : sets < 5 ? "low" : sets < 10 ? "some" : sets <= 20 ? "good" : "high"; }

  return { oneRepMax: oneRepMax, brzycki: brzycki, weightFor: weightFor, roundTo: roundTo, plates: plates, warmUp: warmUp,
           barProblem: barProblem, workingWeight: workingWeight,
           recommend: recommend, weeklySets: weeklySets, verdict: verdict };
})();
