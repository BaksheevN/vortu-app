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
// The bar and the working weight (review of 2026-12-30: 20 kg × 1 gave 3 × 8 with 20 kg, a weight for one rep).
function sets(weight, reps, bar, step, target, spare) { var max = Vortu.oneRepMax(weight, reps); return Vortu.barProblem(weight, max, target, spare, bar) || Vortu.workingWeight(max, target, spare, step); }
is("bar too heavy: 20 × 1", sets(20, 1, 20, 2.5, 8, 2), "bar"); is("bar too heavy: 20 × 3", sets(20, 3, 20, 2.5, 8, 2), "bar");
is("entered less than the bar", sets(10, 1, 20, 2.5, 8, 2), "entered"); is("80 × 6", sets(80, 6, 20, 2.5, 8, 2), 72.5);
is("80 × 6 plates", 20 + 2 * Vortu.plates(72.5, 20, [25, 20, 15, 10, 5, 2.5, 1.25]).reduce(function (a, b) { return a + b; }), 72.5);
[[20, 2.5], [15, 2.5], [10, 2.5], [45, 5], [35, 5], [15, 5]].forEach(function (b) {
  var bar = b[0], step = b[1], max = bar * (1 + 10 / 30);
  is("just under the bar " + b, Vortu.barProblem(bar * 2, max - 0.01, 8, 2, bar), "bar");
  is("exactly the bar " + b, [Vortu.barProblem(bar * 2, max, 8, 2, bar), Vortu.workingWeight(max, 8, 2, step)], ["", bar]);
  is("just over the bar " + b, [Vortu.barProblem(bar * 2, max + 0.01, 8, 2, bar), Vortu.workingWeight(max + 0.01, 8, 2, step)], ["", bar]);
  is("lifted the empty bar " + b, Vortu.barProblem(bar, bar * 2, 8, 2, bar), "");
});
is("no bar, light", [sets(2, 1, 0, 1, 8, 2), sets(0.5, 1, 0, 1, 8, 2)], [1, 0.38]);
var wrong = 0;
[[20, 2.5], [15, 2.5], [10, 2.5], [0, 1], [45, 5], [35, 5], [15, 5], [0, 2.5]].forEach(function (b) { for (var w = 1; w <= 300; w += 0.5) for (var r = 1; r <= 12; r++) {
  var max = Vortu.oneRepMax(w, r);
  [3, 4, 5, 6, 8, 10, 12, 15].forEach(function (t) { for (var s = 0; s <= 3; s++) {
    if (Vortu.barProblem(w, max, t, s, b[0])) continue;
    var work = Vortu.workingWeight(max, t, s, b[1]);
    // Never a weight the same formula says can't be lifted for these reps, never under the bar, always loadable.
    if (!(work > 0) || work > Vortu.weightFor(max, t) + 0.006 || work < b[0] - 1e-9 || (b[0] && Vortu.plates(work, b[0], b[1] === 5 ? [45, 35, 25, 10, 5, 2.5] : [25, 20, 15, 10, 5, 2.5, 1.25]) === null)) wrong++;
  } });
} });
is("every working weight can be done and loaded", wrong, 0);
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
