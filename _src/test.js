// The JavaScriptCore shell runs it from _src: jsc logic.js test.js
var failed = 0;
function is(label, got, want) { if (JSON.stringify(got) !== JSON.stringify(want)) { failed++; print("FAIL " + label + ": " + JSON.stringify(got) + " ≠ " + JSON.stringify(want)); } }
is("Epley", Vortu.oneRepMax(80, 6), 96); is("one rep", Vortu.oneRepMax(100, 1), 100);
is("Brzycki", Math.round(Vortu.brzycki(80, 6)), 93); is("back", Math.round(Vortu.weightFor(96, 6)), 80);
is("round", Vortu.roundTo(71.3, 2.5), 72.5);
is("plates", Vortu.plates(100, 20, [25, 20, 15, 10, 5, 2.5, 1.25]), [25, 15]); is("empty", Vortu.plates(20, 20, [25]), []);
is("lb", Vortu.plates(225, 45, [45, 35, 25, 10, 5, 2.5]), [45, 45]); is("under", Vortu.plates(15, 20, [25]), null);
is("warm-up", Vortu.warmUp(100, 20, 2.5).map(function (s) { return s.weight + "x" + s.reps; }), ["20x10", "50x5", "70x3", "85x1"]);
is("light warm-up", Vortu.warmUp(25, 20, 2.5).map(function (s) { return s.weight; }), [20, 22.5]);
var P = [["gym-basics", "program", "beginner", 2], ["three-day", "program", "intermediate", 3], ["four-day", "program", "advanced", 4], ["fat", "fatBurning", "advanced", 3],
  ["hiit-b", "hiit", "beginner", 2], ["hiit-i", "hiit", "intermediate", 2], ["hiit-a", "hiit", "advanced", 2], ["home-b", "home", "beginner", 4], ["home-i", "home", "intermediate", 4], ["home-a", "home", "advanced", 4]]
  .map(function (p) { return { id: p[0], kind: p[1], level: p[2], days: p[3] }; });
function pick(goal, place, level, days) { return Vortu.recommend({ goal: goal, place: place, level: level, days: days }, P).plan.id; }
is("app: muscle", ["beginner", "intermediate", "advanced"].map(function (l) { return pick("muscle", "gym", l, 5); }), ["gym-basics", "three-day", "four-day"]);
is("app: fat", ["beginner", "intermediate", "advanced"].map(function (l) { return pick("fatLoss", "gym", l, 5); }), ["gym-basics", "three-day", "fat"]);
is("app: fit", ["beginner", "intermediate", "advanced"].map(function (l) { return pick("fitness", "gym", l, 5); }), ["gym-basics", "three-day", "four-day"]);
is("fewer days", [pick("muscle", "gym", "intermediate", 2), pick("muscle", "gym", "advanced", 3), pick("fitness", "gym", "advanced", 3), pick("muscle", "gym", "advanced", 2)], ["gym-basics", "three-day", "hiit-a", "gym-basics"]);
["muscle", "fatLoss", "fitness"].forEach(function (g) { ["gym", "home"].forEach(function (pl) { ["beginner", "intermediate", "advanced"].forEach(function (l, i) { [2, 3, 4, 5].forEach(function (d) {
  var r = Vortu.recommend({ goal: g, place: pl, level: l, days: d }, P), rank = ["beginner", "intermediate", "advanced"].indexOf(r.plan.level);
  if (rank > i) is("never harder", r.plan.id, l);
  if (pl === "home" && r.plan.kind !== "home") is("home stays home", r.plan.id, "home");
  if (pl === "gym" && r.plan.days > d) is("fits the days " + [g, l, d], r.plan.days, d);
  if (r.alternatives.some(function (a) { return a.plan === r.plan; }) || r.alternatives.length > 2) is("alternatives", 1, 0);
}); }); }); });
is("sets", Vortu.weeklySets([{ exercise: "a", sets: 4, times: 2 }, { exercise: "b", sets: 3, times: 1 }, { exercise: "?", sets: 3, times: 1 }], { a: { Chest: 1, Triceps: .5 }, b: { Triceps: 1 } }), { Chest: 8, Triceps: 7 });
is("verdict", [0, 4.5, 5, 9.5, 10, 20, 21].map(Vortu.verdict), ["none", "low", "some", "some", "good", "good", "high"]);
print(failed ? failed + " failed" : "tools: all checks passed");
