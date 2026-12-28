"""Texts of the split pages. The week itself comes from week 1 of the app's plan (build.py); {Chest} and the other muscles
in braces become that week's counted sets, so the text can't disagree with the bars.

An example is a general template written for the site, not one of Vortu's plans, and the page says so.
"""

RESEARCH = {
    "frequency": '<a href="https://pubmed.ncbi.nlm.nih.gov/30558493/">a 2019 review of 25 studies</a>',
    "fullbody": '<a href="https://pubmed.ncbi.nlm.nih.gov/38595233/">a 2024 review of 14 studies</a>',
    "rest": '<a href="https://pubmed.ncbi.nlm.nih.gov/39205815/">a 2024 analysis of 9 studies</a>',
    "volume": '<a href="https://pubmed.ncbi.nlm.nih.gov/41343037/">a 2026 analysis of 67 studies</a>',
}

SPLITS = [
dict(
    plan="gym-basics-male", slug="2-day-workout-split", days=2, short="Two days",
    title="2-Day Workout Split: Full Body, Sets and Reps | Vortu",
    description="A 2-day full-body workout split for the gym: every exercise, set and rep, weekly sets per muscle, a dumbbell-only version and a print view.",
    card="Full body twice. The best use of two days, and the easiest start.",
    lead="With two gym days a week, train your whole body both times. You practise the bench press and the squat twice a week, and one missed day doesn't leave a muscle without work. Here is a complete week you can start with.",
    minutes="about 70 minutes", when=["Monday", "Thursday"],
    schedule="Leave at least one day between the two workouts. Monday and Thursday work well; so do Tuesday and Saturday.",
    suits="You are new to lifting, coming back after a break, or simply have two evenings a week. It also fits next to running or a team sport, because there is enough time to recover.",
    run_title="How to do these workouts",
    run=[
        "The treadmill at the start is your warm-up. Before the bench press and the squat, add one or two light sets of the same exercise.",
        "Where the reps go down (12, 10, 10, 8), the weight can go up a little each set. Pick a first weight you could lift about 15 times and stop at 12. If the last set of 8 still feels easy, start heavier next time.",
        "Want to do a pull-up one day? While you are fresh, hang from the bar and lower yourself slowly two or three times. Then do the lat pulldown as written.",
    ],
    sets="The big muscles land between 6 and 10 sets, a solid amount for a first year. The weak spots are the hamstrings with {Hamstrings} sets, because squats barely train them, and the calves ({Calves} sets). If you have ten more minutes, add 3 sets of leg curls or Romanian deadlifts and 3 sets of calf raises to the second day.",
    example=dict(
        title="Only dumbbells? Use this version",
        intro="For home or a small gym you need dumbbells and a bench that tilts. The reps are a guide: on the first four exercises anything from 8 to 12 is fine. Stop with one or two reps left.",
        days=[
            ("Day 1", [("Dumbbell Squat", "3 × 10"), ("Dumbbell Bench Press", "3 × 10"), ("One-Arm Dumbbell Row", "3 × 10<br>each side"), ("Standing Dumbbell Shoulder Press", "2 × 10"), ("Dumbbell Curl", "2 × 12"), ("Plank", "2 × 40 s")]),
            ("Day 2", [("Dumbbell Romanian Deadlift", "3 × 10"), ("Incline Dumbbell Press", "3 × 10"), ("One-Arm Dumbbell Row", "3 × 10<br>each side"), ("Dumbbell Forward Lunge", "3 × 10<br>each side"), ("Dumbbell Lateral Raise", "2 × 15"), ("Lying Dumbbell Extension", "2 × 12")]),
        ]),
    qa=[
        ("Is two days a week enough to build muscle?", "Yes, above all in your first years. What counts most is how many hard sets a muscle gets per week, and {frequency} found no meaningful difference between training a muscle once or more often when the sets are the same. Two days limit how many sets you can fit in, not whether they work."),
        ("Should I split two days into upper and lower body?", "You can, but then each muscle gets one workout a week, and a missed day means two weeks without legs or without upper body. Full body is safer when life gets in the way."),
        ("When should I move to three days?", "When both workouts feel routine, you haven't missed one in about two months, and they start to run past 75 minutes. Then a third day lets you do more sets without longer evenings."),
    ]),
dict(
    plan="three-day-split-male", slug="3-day-workout-split", days=3, short="Three days",
    title="3-Day Workout Split: Chest, Back, Legs + Sets | Vortu",
    description="A 3-day workout split for the gym with every exercise, set and rep, weekly sets per muscle, a push/pull/legs version and a full-body option.",
    card="Chest, back and legs on their own days. The classic for building muscle.",
    lead="Three days give each big muscle its own workout: chest with triceps, back with biceps, legs with shoulders. The muscles that help each other are trained together, so every group gets most of a week to recover.",
    minutes="about 75 minutes", when=["Monday", "Wednesday", "Friday"],
    schedule="Monday, Wednesday and Friday is the usual pattern. Two days in a row also work here, because the next workout uses other muscles.",
    suits="You have trained for half a year or more, know the main lifts and want to build muscle. If you are still learning to squat and bench, start with two full-body days: you will practise each lift twice as often.",
    run_title="How to get stronger on it",
    run=[
        "Sets with falling reps (15, 12, 10, 8, 8) are a ramp: the weight goes up as the reps go down, and the last two sets are the hard ones.",
        "When you hit every rep of an exercise with good form, add the smallest step next time: 2.5 kg (5 lb) on a barbell, the next pair of dumbbells, one plate on a machine. If you miss reps two weeks in a row, stay at that weight.",
        "Write the weights down. Each exercise comes back only after seven days, and nobody remembers 27 sets for that long.",
        "The behind-the-neck press asks for very mobile shoulders. If it pinches, do a normal overhead press in front of your face instead. You lose nothing.",
    ],
    sets="Chest gets {Chest} sets, back {Back}, and the triceps reaches {Triceps} because it also helps in every press. Calves ({Calves}) and hamstrings ({Hamstrings}) are the light spots. If you care about them, add 2 or 3 sets of leg curls and calf raises on leg day.",
    example=dict(
        title="Want each muscle more than once a week?",
        intro="Then do full body three times. The workouts are shorter, 14 or 15 sets each, so you can put real effort into every one. The first two exercises are the heavy ones; stop the others with one or two reps left.",
        days=[
            ("Day 1", [("Barbell Back Squat", "3 × 8"), ("Barbell Bench Press", "3 × 8"), ("Bent-Over Barbell Row", "3 × 10"), ("Dumbbell Lateral Raise", "3 × 12"), ("Rope Pushdown", "2 × 12")]),
            ("Day 2", [("Barbell Romanian Deadlift", "3 × 8"), ("Barbell Overhead Press", "3 × 8"), ("Wide-Grip Lat Pulldown", "3 × 10"), ("Leg Extension", "3 × 12"), ("Hammer Curl", "3 × 10")]),
            ("Day 3", [("Seated Leg Press", "3 × 10"), ("Incline Dumbbell Press", "3 × 10"), ("Seated Cable Row", "3 × 10"), ("Prone Leg Curl", "3 × 12"), ("Standing Calf Raise", "3 × 12")]),
        ]),
    qa=[
        ("Can I turn it into push, pull, legs?", "Easily. Move the shoulder exercises from day 3 to day 1. Day 1 then has all the pushing, day 2 all the pulling, and day 3 only legs. Day 1 gets long, so drop one chest exercise."),
        ("Is it bad to train each muscle once a week?", "No, as long as the week has enough hard sets. In {frequency} muscles grew about the same whether they were trained once or several times a week with the same number of sets. For pure strength in one lift, practising it more often does help."),
        ("3-day split or full body?", "Both work. {fullbody} compared them with equal sets and found similar gains in strength and muscle. Choose the split if you like to finish one muscle properly, and full body if you often miss a day."),
        ("What if I can only come twice this week?", "Don't skip ahead. Do the next workout in the list and carry on from there next week. The order matters more than the calendar."),
    ]),
dict(
    plan="four-day-split-male", slug="4-day-workout-split", days=4, short="Four days",
    title="4-Day Workout Split: Full Week + Upper/Lower | Vortu",
    description="A 4-day workout split for experienced lifters: every exercise, set and rep, weekly sets per muscle, an upper/lower version and a print view.",
    card="More room for back, shoulders and arms. For lifters with experience.",
    lead="Four days let you do more for each muscle without two-hour evenings. This split gives chest and legs one full day each, and trains back and shoulders twice. It is a lot of work, so it suits people who already recover well from three days.",
    minutes="about 75 minutes", when=["Monday", "Tuesday", "Thursday", "Friday"],
    schedule="Two days on, one off, two on, then the weekend free: Monday, Tuesday, Thursday, Friday. Days 2 and 3 both train the back, so put the rest day between them.",
    suits="You have trained for about two years, your lifts go up slowly now, and you sleep and eat enough to recover. If you often feel worn out on three days, a fourth won't fix it.",
    run_title="How to recover from four days",
    run=[
        "Treat only the first two exercises of a day as all-out work. On the smaller ones, stop with one or two reps left.",
        "Rest two to three minutes on squats, deadlifts and bench presses, and one to two on the rest. In {rest} resting more than a minute was slightly better for growth; beyond about 90 seconds it made little difference.",
        "The deadlift sets go from 15 reps down to 8. Keep the first ones light: they are practice and warm-up, not a test.",
        "If your weights drop on several exercises for two weeks, do one week with half the sets. Then go back to the full plan.",
    ],
    sets="This is a high-volume week. The back reaches {Back} sets and the shoulders {Shoulders}, because rows, deadlifts and presses all count toward them. {volume} found that more sets still help, but each extra one adds less. If your lower back is always tired, drop the good mornings first. Calves ({Calves}) and abs ({Abs}) have the most room to grow.",
    example=dict(
        title="The upper/lower version",
        intro="The other popular way to use four days: two for the upper body, two for the lower. Every muscle is trained twice, with fewer sets each time.",
        days=[
            ("Upper 1", [("Barbell Bench Press", "4 × 6"), ("Bent-Over Barbell Row", "4 × 8"), ("Barbell Overhead Press", "3 × 8"), ("Wide-Grip Lat Pulldown", "3 × 10"), ("Hammer Curl", "3 × 10"), ("Skull Crusher", "2 × 10")]),
            ("Lower 1", [("Barbell Back Squat", "4 × 6"), ("Barbell Romanian Deadlift", "3 × 8"), ("Leg Extension", "3 × 12"), ("Standing Calf Raise", "4 × 10"), ("Vertical Knee Raise", "3 × 12")]),
            ("Upper 2", [("Incline Dumbbell Press", "4 × 10"), ("Seated Cable Row", "3 × 10"), ("Dumbbell Lateral Raise", "3 × 15"), ("Face Pull", "3 × 15"), ("Barbell Preacher Curl", "3 × 10"), ("Rope Pushdown", "2 × 12")]),
            ("Lower 2", [("Seated Leg Press", "4 × 10"), ("Prone Leg Curl", "4 × 10"), ("Dumbbell Forward Lunge", "3 × 10<br>each side"), ("Seated Calf Raise", "4 × 15"), ("Decline Sit-Up", "3 × 15")]),
        ]),
    qa=[
        ("Is a 4-day split better than a 3-day split?", "Only if you use the extra day for more good sets and still recover. With the same weekly sets, results are about the same. Four days make it easier to fit the sets in and keep each workout under control."),
        ("Upper/lower or this split?", "Upper/lower if you want to bench and squat twice a week, which helps strength. This split if you like to focus on one or two muscles a day, or your arms and shoulders need more work."),
        ("Can a beginner do a 4-day split?", "It won't hurt, but it isn't faster. A beginner grows from far fewer sets and gains more from repeating the main lifts. Start with two or three days and add the fourth when the progress slows."),
        ("Can I do four days in a row?", "You can, but the back days would come one after the other and the last workouts suffer. One rest day in the middle is worth more than a longer weekend."),
    ]),
]

HUB = dict(
    title="Workout Splits: 2, 3 or 4 Days a Week? | Vortu",
    description="Which workout split fits your week? Compare 2, 3 and 4 gym days by time, sets per muscle and experience, and get a full week of exercises.",
    lead="Pick the number of days you can keep up in a busy week, not in a perfect one. Every split here comes with the full first week: exercises, sets and reps.",
    text=[
        ("How many days a week should you train?", "Two days are enough to get clearly stronger in your first year. Three suit most people who want to build muscle. Four make sense when three no longer move your weights and you recover well. A plan you do for a year beats a harder one you drop in March."),
        ("Does the split itself matter?", "Less than people think. {fullbody} compared split and full-body training with the same number of sets and found similar gains in strength and muscle. The split is a way to fit your sets into the week. What makes muscles grow is enough hard sets and weights that go up over time."),
        ("What about five or six days?", "They can work for experienced lifters, but every extra day adds less than the one before, and a missed workout becomes more likely. If you like being in the gym more often, add a day of easy cardio instead of a fifth hard workout."),
    ])
