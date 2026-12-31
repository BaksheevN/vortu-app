"""Exercise pages, part 2 (written 2026-12-30). The same fields as in content_en.py, plus main (a closer
name for the main muscle than the app's group) and worked: what to know about the
muscles, added after the automatic sentence "It mainly works the …"."""

EXERCISES = {
# Chest
"Incline Barbell Bench Press": dict(
    slug="incline-bench-press", aka="incline bench press",
    lead="The incline bench press is the barbell press for the upper chest. The bench is raised, the bar comes down higher on your body, and the front of the shoulders helps more than on a flat bench.",
    helpers=["Front shoulders", "Triceps"],
    worked="The steeper the bench, the more the shoulders take over. At about 30° most people still feel it in the chest.",
    mistakes=[
        ("Lowering the bar to the same spot as on a flat bench", "Bring it to just below your collarbones. Lower down, your forearms tilt and the press gets weak and wobbly."),
        ("Lifting your hips to get the last reps", "That turns it back into a flat press. Keep your hips on the bench and take a little weight off."),
        ("Unracking with bent arms", "Set the hooks so the bar is almost at arm's length. Taking it out of the rack should not cost you a rep."),
    ],
    load="Expect to press less than on a flat bench, often a fifth less. Start with the empty bar, then build up in small steps to sets of 8 to 12.",
    qa=[
        ("What angle is best for the incline bench press?", "30° to 45°. If your gym's bench has only fixed notches, take the lower one. If the bench is fixed at 45°, that works too; just expect more work for the shoulders."),
        ("Should I do incline or flat bench first?", "Whichever matters more to you, because the second one is done tired. If your upper chest lags behind, start with the incline for a couple of months."),
    ],
    swaps=[("Incline Dumbbell Press", "Easier on the shoulders, each arm on its own"), ("Barbell Bench Press", "More weight, more of the whole chest"), ("Incline Dumbbell Fly", "Upper chest without the triceps")]),
"Cable Chest Fly": dict(
    slug="cable-fly", aka="cable crossover",
    lead="The cable fly trains the chest without the triceps getting in the way. Unlike dumbbells, the cables keep pulling at the top of the movement, so the chest works from start to finish.",
    helpers=["Front shoulders"],
    worked="The height of the pulleys shifts the work a little: from high to low you feel the lower chest more, from low to high the upper chest.",
    mistakes=[
        ("Pressing instead of hugging", "If your elbows bend and straighten, it is a press. Set a slight bend and keep it, as if you were hugging a tree."),
        ("Standing square and losing balance", "Put one foot in front of the other and lean in a little. Switch the front foot every set."),
        ("Letting the cables yank your arms back", "Stop when your hands are level with your chest. Further back the shoulders carry the load, not the chest."),
    ],
    load="The numbers on cable stacks differ from gym to gym, so go by feel: 12 to 15 slow reps where the last two are hard but your elbows don't start to bend.",
    qa=[
        ("High, middle or low pulleys?", "Shoulder height is a good default. Use the high setting if you want to feel the lower chest and the low one for the upper chest. The difference is smaller than the difference between hard and easy sets."),
        ("Cable fly or dumbbell fly?", "Cables pull all the way, dumbbells are heaviest only at the bottom. Cables are also kinder to the shoulders. If both are free, take the cables."),
    ],
    swaps=[("Pec Deck", "The same movement, no balance needed"), ("Dumbbell Fly", "When the cables are taken"), ("Incline Cable Fly", "On a bench, for the upper chest")]),
"Incline Dumbbell Fly": dict(
    slug="incline-dumbbell-fly", aka="incline chest fly",
    lead="The incline dumbbell fly stretches and trains the upper chest with light weights. It comes after your presses, when the triceps are tired but the chest still has something left.",
    helpers=["Front shoulders"],
    worked="The triceps stay out of it, because your elbows don't move. That is the point of doing it after presses.",
    mistakes=[
        ("Going as low as possible", "Stop when your elbows are level with your shoulders. Below that the shoulder joint takes the load."),
        ("Straight arms", "A slight bend protects the elbows. Set it at the top and don't change it."),
        ("Weights from your pressing sets", "A fly is a long lever. Half of what you press, or less, is normal."),
    ],
    load="Start with a pair you could press 25 times. Do 10 to 15 slow reps, about two seconds down, and add reps before you add weight.",
    qa=[
        ("Is the incline fly necessary if I do incline presses?", "No. Presses do most of the work. A fly is a good extra when you want more chest work without tiring your triceps."),
        ("Why do I feel it in my shoulders?", "Usually the bench is too steep or the dumbbells go too low. Set the bench to 30° and stop at shoulder level."),
    ],
    swaps=[("Incline Cable Fly", "The same angle with a steady pull"), ("Incline Dumbbell Press", "More weight, triceps help"), ("Dumbbell Fly", "The flat version")]),
"Chest Dip": dict(
    slug="chest-dip", aka=None,
    lead="The chest dip uses the same bars as the triceps dip, but your elbows point out to the sides and the chest does the pushing. It needs no weights, and it is harder than it looks.",
    helpers=["Triceps", "Front shoulders"],
    worked="Where your elbows go decides what works: out to the sides is chest, back along the body is triceps.",
    mistakes=[
        ("Dropping to the bottom", "Lower for two seconds. The bottom is where shoulders get hurt, and speed makes it worse."),
        ("Going too deep", "Upper arms level with the floor is enough. Deeper adds strain, not chest."),
        ("Elbows drifting back", "Then it becomes a triceps dip. Think of pushing the bars toward each other as you rise."),
    ],
    load="If you can't do five clean dips, use the assisted dip machine or a band under your knees. When you can do three sets of 12, hold a light dumbbell between your feet.",
    qa=[
        ("Are chest dips bad for the shoulders?", "Not for healthy shoulders at a sensible depth. If you feel pain at the front of the shoulder, stop: a machine or dumbbell press trains the same muscles without that stretch."),
        ("Can dips replace the bench press?", "For building the chest and triceps, they can carry a lot of the work. Pressing is easier to load in small steps, so most plans keep both."),
    ],
    swaps=[("Parallel Bar Dip", "The triceps version on the same bars"), ("Smith Machine Decline Press", "A similar angle with more control"), ("Push-Up", "Easier, no bars needed")]),
"Dumbbell Pullover": dict(
    slug="dumbbell-pullover", aka=None,
    lead="The dumbbell pullover moves one weight in an arc from behind your head to over your chest. It stretches the chest and the lats at once, which few other exercises do.",
    helpers=["Lats", "Triceps"],
    worked="But the back works too. With the elbows slightly bent and close, most people feel the chest more; with straighter arms and a longer reach, the lats join in more.",
    mistakes=[
        ("Bending the elbows on the way down", "Then it becomes a triceps exercise. Fix the bend at the top and move only at the shoulders."),
        ("Letting the ribs flare", "Keep your lower back close to the bench. If it arches, you have gone too far back."),
        ("Holding the dumbbell loosely", "Press both palms flat under the top plate, thumbs around the handle. Check that the plates are tight."),
    ],
    load="Start lighter than you think, about the dumbbell you use for one-arm rows or less. Do 10 to 15 reps and let the stretch, not the weight, make it hard.",
    qa=[
        ("Is the pullover a chest or a back exercise?", "It is both, and that is fine. In most plans it sits at the end of chest day. If you want only the lats, the straight-arm pulldown is the clearer choice."),
        ("Should I lie along the bench or across it?", "Along the bench is steadier and easier to learn. Lying across it lets the hips drop and gives more stretch, but it asks for more control."),
    ],
    swaps=[("Straight-Arm Pulldown", "The lats on a cable"), ("Cable Chest Fly", "Only the chest"), ("Dumbbell Fly", "Chest with two dumbbells")]),
# Back
"Wide-Grip Pull-Up": dict(
    slug="pull-up", aka="pull-up",
    lead="The pull-up is the classic test of back strength: you lift your whole body with your arms. The wide grip puts the lats in charge and lets the biceps help less.",
    helpers=["Biceps", "Upper back", "Forearms"],
    worked="A narrower grip gives the biceps more of the work, which is why most people can do more reps that way.",
    mistakes=[
        ("Starting every rep from bent arms", "Lower until your arms are straight. Half reps hide how strong you really are."),
        ("Kicking and swinging", "Cross your feet, tighten your stomach and glutes, and pull. A swing gives you the rep but not the training."),
        ("Reaching with the chin", "Pull your elbows toward your ribs. The chin gets over the bar by itself."),
    ],
    load="Can't do one yet? Stand on a box, start at the top and lower yourself for five seconds. Three to five of those, twice a week, plus lat pulldowns. When you can do ten clean reps, add a little weight with a belt.",
    qa=[
        ("How wide should my grip be?", "A hand's width outside each shoulder. Much wider shortens the movement and is hard on the shoulders without giving the lats more."),
        ("Pull-up or lat pulldown?", "The movement is nearly the same. The pulldown lets you choose the weight, so it is better for learning and for higher reps. The pull-up is the goal many people train for. Doing both works well."),
    ],
    swaps=[("Wide-Grip Lat Pulldown", "The same pull with a weight you choose"), ("Narrow-Grip Pull-Up", "More help from the biceps"), ("One-Arm Dumbbell Row", "When there is no bar")]),
"Close-Grip Lat Pulldown": dict(
    slug="close-grip-lat-pulldown", aka="V-bar pulldown",
    lead="With the V-handle your palms face each other and your elbows travel close to your body. The pull feels stronger and more natural than with a wide bar, so it is a good first back exercise.",
    helpers=["Biceps", "Upper back"],
    worked="Compared with a wide grip, the biceps help more and the lats move through a longer range. For back growth the two are close.",
    mistakes=[
        ("Turning it into a row", "Lean back only a little, about 10 to 15°, and stay there."),
        ("Stopping at the chin", "Bring the handle to your upper chest and push your chest up to meet it."),
        ("Letting the weight pull you off the seat", "Set the pads so your thighs are held down firmly before you start."),
    ],
    load="You will usually handle a bit more than with the wide bar. Choose a weight you can hold at your chest for a second in every rep, and do 8 to 12.",
    qa=[
        ("Close grip or wide grip for a wider back?", "Both train the lats. Pick the one you feel more and can do without shoulder trouble, or use them on different days."),
        ("Where should the handle touch?", "At the top of your chest. Pulling lower rounds your shoulders forward and takes the work off your back."),
    ],
    swaps=[("Wide-Grip Lat Pulldown", "Less biceps"), ("Seated Cable Row", "The same handle, pulling from the front"), ("Narrow-Grip Pull-Up", "With your own weight")]),
"Hyperextension": dict(
    slug="hyperextension", main="lower back", aka="back extension",
    lead="The hyperextension, or back extension, trains the lower back together with the glutes and hamstrings. Despite the name, you stop when your body is straight, not bent backward.",
    helpers=["Glutes", "Hamstrings"],
    worked="Round your upper back slightly and squeeze the glutes, and the glutes take more. Keep the back flat, and the lower back works harder.",
    mistakes=[
        ("Arching at the top", "End in a straight line from head to heels. Going higher only squeezes the lower back."),
        ("Pad too high", "It should sit just below your hip bones, so you can fold at the hips. On your stomach it blocks the movement."),
        ("Swinging up", "Take two seconds each way. If you need a swing, do fewer reps."),
    ],
    load="Your own weight is enough at first. When you can do three sets of 15 slow reps, hold a small plate against your chest.",
    qa=[
        ("Is it safe for the lower back?", "Done slowly and without arching, it is one of the gentler ways to strengthen it. If you already have back pain, ask a doctor or physiotherapist before you train it."),
        ("Before or after deadlifts?", "After, as a lighter finish. One or two easy sets before can work as a warm-up, but don't tire your lower back before a heavy lift."),
    ],
    swaps=[("Good Morning", "The same movement with a bar"), ("Superman", "On the floor, no machine"), ("Barbell Romanian Deadlift", "Heavier, more hamstrings")]),
"Good Morning": dict(
    slug="good-morning", main="lower back", aka="good morning exercise",
    lead="The good morning looks like a bow with a bar on your back. It teaches you to move at the hips with a flat back, the same skill you need for deadlifts and squats.",
    helpers=["Hamstrings", "Glutes"],
    worked="The lower back holds you flat while the hamstrings and glutes bring you up. You should feel a stretch in the back of your thighs, not a pinch in your spine.",
    mistakes=[
        ("Rounding to get lower", "Stop where your back is still flat. For many people that is well before level with the floor."),
        ("Bar on the neck", "Let it rest on the muscles of your upper back, as in a squat, and hold it tight."),
        ("Squatting down", "Your knees stay slightly bent and still. Push your hips back, as if closing a car door behind you."),
    ],
    load="Learn it with the empty bar, or even a broomstick. A quarter to a third of your squat is plenty for sets of 8 to 12. This is not a lift for records.",
    qa=[
        ("Why is it called a good morning?", "Because the movement looks like a polite bow. The bar on your back is the only difference."),
        ("Good morning or Romanian deadlift?", "Same hip movement, different place for the weight. The Romanian deadlift is easier to learn and to load, because the bar hangs from your hands. The good morning trains the back more with less weight."),
    ],
    swaps=[("Barbell Romanian Deadlift", "Easier to learn, more weight"), ("Hyperextension", "No bar on your back"), ("Dumbbell Romanian Deadlift", "A gentler start at home")]),
"Dumbbell Shrug": dict(
    slug="dumbbell-shrug", main="upper traps", aka=None,
    lead="The shrug is a short, simple movement: lift your shoulders toward your ears and lower them. It trains the upper trapezius, the muscle between your neck and shoulders.",
    helpers=["Forearms"],
    worked="They also work in deadlifts, rows and upright rows, so you may need fewer shrugs than you think.",
    mistakes=[
        ("Rolling the shoulders", "Go straight up and straight down. Circles add nothing and can irritate the joint."),
        ("Bending the elbows", "Your arms are ropes. If they bend, the biceps start to lift."),
        ("Tiny, fast reps", "Lift as high as you can, hold for a second, lower for two."),
    ],
    load="You can go fairly heavy, but only as long as you can hold the top for a second. 10 to 15 reps suit this short movement best.",
    qa=[
        ("Dumbbells or a barbell for shrugs?", "Dumbbells hang at your sides, so nothing rubs against your thighs. A barbell allows more weight. For most people the dumbbells feel better."),
        ("Do shrugs make the neck thicker?", "They build the slope between neck and shoulders, not the neck itself."),
    ],
    swaps=[("Barbell Upright Row", "Traps together with the shoulders"), ("Deadlift", "Works the traps as part of a big lift"), ("Face Pull", "The middle and rear part of the upper back")]),
# Shoulders
"Seated Dumbbell Shoulder Press": dict(
    slug="seated-dumbbell-shoulder-press", main="front shoulders", aka="seated dumbbell press",
    lead="Sitting with your back against a pad takes your legs and lower back out of the press, so the shoulders do the work. It is the easiest way to press heavy dumbbells overhead.",
    helpers=["Triceps", "Upper chest"],
    worked="The sides of the shoulders get some work, the rear almost none, so pair the press with lateral raises and a row.",
    mistakes=[
        ("Sliding down and arching", "Sit all the way back and set the backrest one notch away from upright. A big arch turns it into an incline press."),
        ("Elbows straight out to the sides", "Bring them a little forward, so you can just see them. That is kinder to the shoulders."),
        ("Clapping the dumbbells at the top", "Stop just before they touch and keep them over your shoulders."),
    ],
    load="Getting the dumbbells up is part of the exercise: rest them on your knees and kick them up one at a time. If you can't do that safely, they are too heavy. Sets of 8 to 12 work well.",
    qa=[
        ("Seated or standing shoulder press?", "Seated for more weight and more shoulder work, standing for more work for your stomach and balance. For building shoulders, seated is the simpler choice."),
        ("How low should I go?", "Until the dumbbells are at shoulder height, beside your ears or chin. Lower is fine only if your shoulders feel good there."),
    ],
    swaps=[("Standing Dumbbell Shoulder Press", "No bench needed"), ("Smith Machine Shoulder Press", "The bar moves on rails"), ("Barbell Overhead Press", "Heavier, standing")]),
"Standing Dumbbell Shoulder Press": dict(
    slug="standing-dumbbell-shoulder-press", main="front shoulders", aka="standing dumbbell press",
    lead="Pressing dumbbells overhead while you stand trains the shoulders, and your whole middle has to keep you upright. You need two dumbbells and nothing else, so it is a good press for home.",
    helpers=["Triceps", "Abs"],
    worked="Your stomach and glutes work the whole time to stop you from leaning back. You will feel them the next day if you are new to it.",
    mistakes=[
        ("Leaning back", "Squeeze your glutes and pull your ribs down before every rep."),
        ("Pushing with the legs", "Bent knees make it a push press. Keep your legs straight but not locked."),
        ("Pressing forward", "Finish with the dumbbells over your shoulders, arms beside your ears."),
    ],
    load="Take about 10 to 20% less than you use seated. If your lower back arches in the last reps, stop the set there.",
    qa=[
        ("Can I press one arm at a time?", "Yes. It makes your side muscles work harder to keep you straight, and it helps when one arm is weaker. Start with the weaker arm."),
        ("Palms forward or facing each other?", "Both are fine. Palms facing each other often feels better if your shoulders are stiff."),
    ],
    swaps=[("Seated Dumbbell Shoulder Press", "Back support, more weight"), ("Barbell Overhead Press", "The barbell version"), ("Dumbbell Lateral Raise", "The side of the shoulders only")]),
"Smith Machine Shoulder Press": dict(
    slug="smith-machine-shoulder-press", main="front shoulders", aka="smith machine overhead press",
    lead="In the Smith machine the bar runs on rails, so you can push close to your limit without worrying about balance. That makes it a good shoulder press for training alone.",
    helpers=["Triceps", "Upper chest"],
    worked="The triceps finish every rep. Because nothing wobbles, you can put all your effort into the press.",
    mistakes=[
        ("Bench in the wrong place", "Lower the empty bar first. It should pass just in front of your face and end near your chin."),
        ("Lowering to the chest", "Chin height is enough. Lower than that, most people start to arch."),
        ("Not setting the stops", "Put the safety stops just below your lowest point. Then a missed rep is no problem."),
    ],
    load="Many Smith bars are lighter than a normal one, often 7 to 15 kg (15 to 35 lb), so don't compare the numbers. Add 2.5 kg (5 lb) whenever you finish all sets of 8 to 10.",
    qa=[
        ("Is the Smith machine worse than free weights?", "For building the shoulders it works well. Free weights also train your balance. Using both over the year gives you the good sides of each."),
        ("In front or behind the neck?", "In front suits almost everyone. Behind the neck needs very mobile shoulders and light weights; if it pinches, stay in front."),
    ],
    swaps=[("Seated Dumbbell Shoulder Press", "Each arm on its own"), ("Barbell Overhead Press", "Free weight, standing"), ("Dumbbell Lateral Raise", "The side of the shoulders")]),
"Barbell Upright Row": dict(
    slug="barbell-upright-row", aka="upright row",
    lead="The upright row lifts a bar along your body to chest height. It trains the side of the shoulders and the upper traps at the same time, two areas that presses hardly reach.",
    helpers=["Upper traps", "Biceps"],
    worked="A wider grip puts more on the sides of the shoulders, a narrow one more on the traps.",
    mistakes=[
        ("Pulling to the chin", "Stop when your elbows reach shoulder height. Higher is where shoulders start to pinch."),
        ("Hands very close together", "Take the bar about shoulder-width apart, or a little wider."),
        ("Lifting with the wrists", "Lead with the elbows and let the hands hang below them."),
    ],
    load="Use less than for a curl at first and do 10 to 15 reps. If the bar jerks past your stomach, it is too heavy.",
    qa=[
        ("Is the upright row bad for the shoulders?", "It has that reputation because of the narrow grip and pulling too high. With a wider grip and elbows no higher than the shoulders, most people do fine. If it pinches anyway, use lateral raises."),
        ("Barbell or dumbbells?", "Dumbbells let your hands find their own path, which is easier on the wrists and shoulders. The barbell is simpler to load."),
    ],
    swaps=[("Dumbbell Upright Row", "A freer path for the shoulders"), ("Dumbbell Lateral Raise", "Side of the shoulders, no traps"), ("Dumbbell Shrug", "Only the traps")]),
"Bent-Over Lateral Raise": dict(
    slug="bent-over-lateral-raise", main="rear shoulders", aka="rear delt fly",
    lead="The bent-over lateral raise trains the back of the shoulders, the part you don't see in the mirror and most people forget. All it takes is a pair of light dumbbells.",
    helpers=["Upper back"],
    worked="So it counts as shoulder work, not back work. If you squeeze your shoulder blades hard, the upper back takes over.",
    mistakes=[
        ("Standing too upright", "Fold until your back is almost level with the floor. Upright, it becomes a normal lateral raise."),
        ("Pulling the elbows back", "Move the dumbbells out to the sides, like opening wings. Back is a row."),
        ("Swinging the body", "Rest your forehead on a high bench if you can't keep still."),
    ],
    load="Lighter than your normal lateral raise. If you can hold the top for a second in 12 to 20 reps, the weight is right.",
    qa=[
        ("How often should I train the rear shoulders?", "They also work in every row. Two or three sets once or twice a week on top of that are enough for most people."),
        ("What if my lower back gets tired first?", "Sit on the edge of a bench and lean over your thighs, or use the reverse pec deck."),
    ],
    swaps=[("Seated Bent-Over Lateral Raise", "Easier on the lower back"), ("Reverse Pec Deck", "The machine keeps you still"), ("Face Pull", "On a cable, with the upper back")]),
"Dumbbell Front Raise": dict(
    slug="dumbbell-front-raise", main="front shoulders", aka=None,
    lead="The front raise trains the front of the shoulders alone. It is easy to learn, but not everyone needs it: every press you do already works the same muscle.",
    helpers=["Upper chest"],
    worked="The upper chest helps a little. The sides and the rear of the shoulders get almost nothing, so they need their own exercises.",
    mistakes=[
        ("Rocking to start the rep", "Stand with your back against a wall for one set. You will see at once if you were swinging."),
        ("Lifting above eye level", "Shoulder height is enough. Above it the traps take over."),
        ("Dropping the weights", "Lower for two seconds. That half of the rep counts too."),
    ],
    load="Take the same dumbbells as for lateral raises, or a little more. 10 to 15 reps, arms almost straight.",
    qa=[
        ("Do I need front raises if I bench press?", "Often not. If you do two or more presses a week, the side and rear shoulders deserve the time more. Front raises make sense when you press little or want extra shoulder work."),
        ("Both arms together or alternating?", "Together saves time. Alternating makes it easier to stand still. Use whichever keeps your body quiet."),
    ],
    swaps=[("Alternating Front Raise", "One arm at a time"), ("Dumbbell Lateral Raise", "Usually the better use of your time"), ("Front Plate Raise", "With one plate")]),
# Arms
"Dumbbell Curl": dict(
    slug="dumbbell-curl", aka="biceps curl",
    lead="The dumbbell curl is the basic biceps exercise. Each arm lifts its own weight, so the stronger arm can't help the weaker one.",
    helpers=["Forearms"],
    worked="With the palms facing forward the biceps lead. Turn the palms toward each other and more of the work moves to the forearm and the muscle under the biceps.",
    mistakes=[
        ("Swinging the hips", "If your hips move, the weight is too heavy. Stand against a wall for one set to check."),
        ("Elbows travelling forward", "Keep them beside your ribs. When they slide forward, the shoulders take part of the lift."),
        ("Cutting off the bottom", "Lower until your arms are straight. The stretched half of the rep is worth the most."),
    ],
    load="Dumbbells often jump by 2 kg (5 lb), which is a lot for a curl. Work up to 15 clean reps with one pair before you take the next one, and expect to drop back to 8 or so.",
    qa=[
        ("Both arms together or one at a time?", "Together saves time and keeps the biceps busy. One at a time lets you focus and use a little more weight. The results are close."),
        ("How many sets of curls do I need?", "Rows and pulldowns already train the biceps. For most people 4 to 8 sets of curls a week on top of that are enough."),
    ],
    swaps=[("Alternating Dumbbell Curl", "One arm at a time"), ("Hammer Curl", "Palms facing each other"), ("Barbell Preacher Curl", "No way to swing")]),
"Concentration Curl": dict(
    slug="concentration-curl", aka=None,
    lead="In the concentration curl your elbow rests against your thigh, so the upper arm can't move and the biceps has to do the lifting. One light dumbbell is enough.",
    helpers=["Forearms"],
    worked="Nothing else can help much here. That is why the weight feels heavier than in a standing curl.",
    mistakes=[
        ("Elbow resting on top of the thigh", "Put the back of your upper arm against the inside of the thigh, not on it. The arm should hang straight down."),
        ("Lifting the body with the weight", "Stay leaned forward for the whole set. Only the forearm moves."),
        ("Rushing", "One second up, a short squeeze, two or three seconds down."),
    ],
    load="Take about two thirds of the dumbbell you use for standing curls. 10 to 15 reps per arm, at the end of the workout.",
    qa=[
        ("Does the concentration curl build the biceps peak?", "The shape of your biceps is mostly inherited. This curl makes the muscle bigger, and a bigger biceps looks higher, but no exercise changes only the peak."),
        ("Which arm first?", "The weaker one. Then do the same number of reps with the stronger arm, even if it could do more."),
    ],
    swaps=[("One-Arm Dumbbell Preacher Curl", "The arm rests on a pad"), ("Dumbbell Curl", "Both arms, more weight"), ("Hammer Curl", "More forearm")]),
"Close-Grip EZ-Bar Curl": dict(
    slug="ez-bar-curl", aka="EZ curl bar curl",
    lead="The bent EZ bar lets your hands turn slightly inward, which many wrists like better than a straight bar. You still get the main benefit of a barbell curl: more weight, added in small steps.",
    helpers=["Forearms"],
    worked="Because the palms are not fully turned up, the forearms help a little more than with a straight bar.",
    mistakes=[
        ("Leaning back to finish", "Stop the set when you need your back. Two honest reps less is the better deal."),
        ("Bent wrists", "Keep the back of your hand in line with your forearm."),
        ("Curling to the chin", "Chest height is enough. Higher up the elbows drift forward and the biceps gets a rest."),
    ],
    load="Most EZ bars weigh 7 to 10 kg (15 to 25 lb), so weigh yours or ask before you count the plates. Do 8 to 12 reps and go up by the smallest plates you can find.",
    qa=[
        ("EZ bar or straight bar?", "The straight bar turns the palms fully up, the EZ bar is easier on wrists and elbows. If a straight bar feels fine, use either. If it hurts, take the EZ bar."),
        ("Close or wide grip on the EZ bar?", "Take the one that lets your elbows stay beside your ribs. The difference for the biceps is small."),
    ],
    swaps=[("Wide-Grip Barbell Curl", "With a straight bar"), ("Barbell Preacher Curl", "Arms fixed on a pad"), ("Dumbbell Curl", "Each arm on its own")]),
"Wide-Grip Barbell Curl": dict(
    slug="barbell-curl", aka="barbell curl",
    lead="The barbell curl lets you load the biceps more than most other curls. Here the hands are a little wider than the shoulders, which suits people whose elbows point outward.",
    helpers=["Forearms"],
    worked="A wide grip is often said to train the inner part of the biceps and a narrow grip the outer part. Any difference is small; both parts work in every curl.",
    mistakes=[
        ("Throwing the bar with the hips", "Stand tall with your glutes tight. If the bar needs a swing to start, take weight off."),
        ("Grip too wide", "A hand's width outside the shoulders is the limit. Wider strains the wrists and elbows."),
        ("Dropping the bar", "Lower it for two seconds until the arms are straight."),
    ],
    load="Begin with an empty short bar or a light fixed one. Sets of 8 to 12 are a good range; very heavy sets of three or four mostly teach you to swing.",
    qa=[
        ("Why do my wrists hurt?", "A straight bar turns the palms fully up, and not every wrist likes that. Move your hands a little, or change to an EZ bar or dumbbells."),
        ("Barbell or dumbbell curl?", "The barbell makes it easier to add small amounts of weight. Dumbbells show you if one arm is weaker. Using one of each in a week is a simple answer."),
    ],
    swaps=[("Close-Grip EZ-Bar Curl", "Easier on the wrists"), ("Dumbbell Curl", "Each arm on its own"), ("Barbell Preacher Curl", "Stricter")]),
"Close-Grip Bench Press": dict(
    slug="close-grip-bench-press", aka=None,
    lead="The close-grip bench press is the heaviest way to train the triceps. It is a normal bench press with the hands at shoulder width and the elbows close to the body.",
    helpers=["Chest", "Front shoulders"],
    worked="The chest still works a lot. The narrower grip bends the elbows more, and that gives the triceps a bigger share.",
    mistakes=[
        ("Hands almost touching", "That bends the wrists and makes the bar tip. Shoulder width is close enough."),
        ("Elbows opening out", "Keep them near your ribs, or it turns into a normal bench press."),
        ("Lowering to the upper chest", "Bring the bar to the lower chest, so your forearms stay upright."),
    ],
    load="Expect to use less than on your normal bench press, often 10 to 20% less. Press inside a rack with safety bars or with a spotter, as with any bench press. 6 to 10 reps work well.",
    qa=[
        ("How narrow should the grip be?", "About as wide as your shoulders. Check at the bottom: your forearms should point straight up."),
        ("Before or after the normal bench press?", "After, or on another day. If your triceps are tired first, your bench press suffers."),
    ],
    swaps=[("Parallel Bar Dip", "With your own weight"), ("Skull Crusher", "Only the triceps"), ("Barbell Bench Press", "Wider grip, more chest")]),
"Parallel Bar Dip": dict(
    slug="triceps-dip", aka="triceps dip",
    lead="Dips on parallel bars train the triceps with your whole body weight. Stay upright and keep your elbows back; that is what separates the triceps dip from the chest dip.",
    helpers=["Chest", "Front shoulders"],
    worked="The more you lean forward, the more the chest takes over. Upright, the triceps do most of the pushing.",
    mistakes=[
        ("Shoulders up at the ears", "Push yourself tall before the first rep and keep your neck long."),
        ("Going too deep", "Stop when your upper arms are about level with the floor."),
        ("Bouncing out of the bottom", "Lower for two seconds and push up without a jerk."),
    ],
    load="Can't do five yet? Use the assisted machine, a band under your knees, or lower yourself slowly from the top. From three sets of 12, add a little weight on a belt.",
    qa=[
        ("Bench dips or parallel bar dips?", "Bench dips are easier to set up, because part of your weight rests on your feet. The bars are harder and let your shoulders move more freely. Move to the bars when bench dips get easy."),
        ("Which bars should I use?", "Narrow ones, about shoulder width. Wide bars push the elbows out and move the work to the chest."),
    ],
    swaps=[("Bench Dip", "Easier, at home"), ("Machine Dip", "You choose the weight"), ("Close-Grip Bench Press", "With a barbell")]),
"Bench Dip": dict(
    slug="bench-dip", aka="triceps bench dip",
    lead="The bench dip trains the triceps with nothing more than a bench or a sturdy chair. Your feet stay on the floor and carry part of your weight, so you can make it as easy as you need.",
    helpers=["Front shoulders", "Chest"],
    worked="The front of the shoulders is stretched at the bottom, which is why depth matters here.",
    mistakes=[
        ("Hips drifting away from the bench", "Keep your back close enough to almost brush the edge. Further away, the shoulders pay for it."),
        ("Going too low", "Stop when your upper arms are level with the floor, or earlier if your shoulders complain."),
        ("Pushing with the legs", "Your heels rest on the floor. If you push with them, bend your knees less or put less weight on your feet."),
    ],
    load="Bend your knees to make it easier, straighten your legs to make it harder. When 15 to 20 reps feel easy, change to parallel bars instead of piling weight on your lap.",
    qa=[
        ("Are bench dips bad for the shoulders?", "They put the shoulder in a stretched position, and some people don't like that. Stay shallow and close to the bench. If it still hurts, do pushdowns or narrow push-ups instead."),
        ("Can I use a chair at home?", "Yes, if it can't slide or tip. Put it against a wall and test it with your weight first."),
    ],
    swaps=[("Floor Dip", "Lower and easier"), ("Parallel Bar Dip", "The next step up"), ("Rope Pushdown", "In the gym, easy on the shoulders")]),
"Straight-Bar Pushdown": dict(
    slug="triceps-pushdown", aka="triceps pushdown",
    lead="The straight-bar pushdown is the simplest cable exercise for the triceps. The bar is steady in your hands, so you can use a bit more weight than with a rope.",
    helpers=["Forearms"],
    worked="All three parts of the triceps straighten the elbow, so all of them work here. An overhead exercise adds the stretch that a pushdown can't give.",
    mistakes=[
        ("Pressing with your body weight", "If you hang over the bar, you are not doing a pushdown any more. Stand upright and take a plate off."),
        ("Elbows flaring and moving", "Pin them to your ribs. Only the forearms move."),
        ("Letting the bar fly up", "Stop at chest height and take two seconds to get there."),
    ],
    load="Cable stacks differ from gym to gym, so write down which machine you used. 10 to 15 reps, with a clear squeeze when the arms are straight.",
    qa=[
        ("Overhand or underhand grip?", "Overhand is stronger and is the usual choice. Underhand feels different but is limited by your grip. It does not reach a separate part of the triceps."),
        ("Is it the same as a lat pushdown?", "No. In a triceps pushdown the elbows bend and straighten. In a lat pushdown, also called a straight-arm pulldown, the arms stay straight and the back does the work."),
    ],
    swaps=[("Rope Pushdown", "A longer finish, easier on the wrists"), ("Close-Grip Bench Press", "Heavier"), ("Bench Dip", "At home")]),
"One-Arm Overhead Dumbbell Extension": dict(
    slug="overhead-triceps-extension", aka="one-arm overhead triceps extension",
    lead="With the arm straight up, the long part of the triceps is stretched, something pushdowns and presses hardly do. One light dumbbell is enough.",
    helpers=[],
    worked="The long head of the triceps crosses the shoulder, so it is stretched only when your arm is raised. That makes this a good partner for pushdowns.",
    mistakes=[
        ("Elbow falling outward", "Hold the working arm just below the elbow with your other hand and keep it pointing up."),
        ("Arching the lower back", "Tighten your stomach and glutes. If it still arches, sit down on a bench with a backrest."),
        ("Fast reps behind the head", "Lower for two or three seconds. You should always know exactly where the dumbbell is."),
    ],
    load="Start very light, 3 to 5 kg (5 to 10 lb), and do 10 to 15 reps. Check that the plates on the dumbbell are tight before it goes over your head.",
    qa=[
        ("One arm or two hands on one dumbbell?", "Two hands let you use more weight and save time. One arm moves more freely and shows you which side is weaker."),
        ("My elbow hurts. What can I do?", "Go lighter and slower, and don't bend the elbow further than feels good. If it still hurts, use pushdowns for a while and have it checked if it doesn't get better."),
    ],
    swaps=[("Standing Dumbbell French Press", "Both hands, one dumbbell"), ("Skull Crusher", "Lying down"), ("Rope Pushdown", "Arms down, easier on the elbows")]),
# Legs
"Bodyweight Squat": dict(
    slug="bodyweight-squat", aka="air squat",
    lead="The bodyweight squat trains the thighs and glutes with no equipment, and it teaches the movement you need for every other squat. Raising your arms in front keeps you balanced.",
    helpers=["Glutes", "Hamstrings", "Abs"],
    worked="The deeper you go, the more the glutes join in.",
    mistakes=[
        ("Heels lifting", "Sit back a little more or stand a little wider. If they still lift, put a thin plate or book under each heel while you work on your ankles."),
        ("Knees falling inward", "Push them out over your toes, above all on the way up."),
        ("Stopping halfway", "Use a low chair as a target: touch it lightly and stand up."),
    ],
    load="There is no weight to add, so slow down first: three seconds down and a one-second pause. When you can do 25 slow reps, hold a dumbbell or move on to lunges.",
    qa=[
        ("Can my knees go past my toes?", "Yes, for most people that is normal in a deep squat. Keep the whole foot on the floor and the knees in line with the toes. If your knees hurt, make the squat shallower and ask a doctor if it doesn't get better."),
        ("How many squats a day should I do?", "Three or four sets of 15 to 20, two or three times a week, do more for you than a hundred easy ones every day. Make them harder over time."),
    ],
    swaps=[("Dumbbell Squat", "The next step up"), ("Reverse Lunge", "One leg at a time"), ("Wall Sit", "Without moving")]),
"Dumbbell Forward Lunge": dict(
    slug="dumbbell-lunge", aka="dumbbell lunge",
    lead="The dumbbell lunge trains one leg at a time, so light weights go a long way. It works the thighs and glutes, and your balance gets better with it.",
    helpers=["Glutes", "Hamstrings", "Forearms"],
    worked="A long step gives the glutes more, a short step the front of the thigh.",
    mistakes=[
        ("Walking a tightrope", "Keep your feet hip-width apart when you step, as if on two rails. Balance gets much easier."),
        ("Pushing off from the toes", "Press the whole front foot, above all the heel, into the floor to come back."),
        ("Falling forward", "Look ahead and keep your chest over your hips. A small lean is fine."),
    ],
    load="Learn it without weights first. Then start with 4 to 6 kg (10 lb) in each hand and do 8 to 12 reps per leg. Your grip or your balance may tire before your legs; that gets better in a few weeks.",
    qa=[
        ("Forward or reverse lunge?", "In the forward lunge you have to stop your body and push it back, which is harder for the knees and for balance. The reverse lunge is easier to learn. Start there if you are not sure."),
        ("Do both legs count as one rep?", "Usually a plan gives reps per leg. Ten reps then means ten on each side, 20 steps in all."),
    ],
    swaps=[("Reverse Lunge", "Easier on the knees and balance"), ("Kettlebell Walking Lunge", "Moving across the room"), ("Step-Up", "With a box or bench")]),
"Reverse Lunge": dict(
    slug="reverse-lunge", aka=None,
    lead="In the reverse lunge you step back instead of forward. Your front foot never leaves the floor, so it is easier to stay balanced and many knees like it better.",
    helpers=["Glutes", "Hamstrings"],
    worked="All of that is in the front leg. The back leg is there for balance, so put as little weight on it as you can.",
    mistakes=[
        ("Step too short", "Step back far enough that your front shin stays almost upright."),
        ("Back foot landing behind the front one", "Step straight back, hips' width apart. Crossing over makes you wobble."),
        ("Pushing off the back foot", "Press through your front heel. Lift the back toes for one rep to see if you can."),
    ],
    load="Start with 8 per leg without weights. When you can do 15 per leg with good balance, hold a dumbbell in each hand.",
    qa=[
        ("Should I alternate legs or finish one side first?", "Alternating gives each leg a short rest and is easier at first. Finishing one side is harder for the muscle. Both work; stay with one for a few weeks so you can compare."),
        ("I feel it in my back leg. Is that wrong?", "A stretch in the front of the back hip is normal. If the back thigh is working hard, shift your weight to the front foot."),
    ],
    swaps=[("Dumbbell Forward Lunge", "Harder, with weights"), ("Step-Up", "Up instead of down"), ("Bodyweight Squat", "Both legs together")]),
"Dumbbell Romanian Deadlift": dict(
    slug="dumbbell-romanian-deadlift", aka="dumbbell RDL",
    lead="The dumbbell Romanian deadlift trains the back of the thighs and the glutes by pushing the hips back. With dumbbells it is easy to learn, and you can do it at home.",
    helpers=["Glutes", "Lower back", "Forearms"],
    worked="You should feel a clear stretch in the hamstrings on the way down. If you feel only your lower back, bend your knees a little more and push your hips further back.",
    mistakes=[
        ("Squatting it", "Your knees bend a little and then stay there. The hips move back, not down."),
        ("Dumbbells swinging away", "Slide them along your thighs and shins, as if painting your legs."),
        ("Reaching for the floor", "Stop at mid-shin, or as soon as your back wants to round. Flexible or not, the floor is not the goal."),
    ],
    load="Start with 8 to 10 kg (20 lb) in each hand if you have trained before, less if you haven't. Lower for three seconds and do 8 to 12 reps.",
    qa=[
        ("Dumbbells or a barbell for RDLs?", "Dumbbells are easier to learn with and can hang beside your legs. A barbell lets you add weight for longer. Change when the heaviest dumbbells feel easy or your grip gives up first."),
        ("How is it different from a deadlift?", "You start standing, the weight doesn't touch the floor between reps, and the knees bend much less. So the hamstrings work more and the thighs less."),
    ],
    swaps=[("Barbell Romanian Deadlift", "Heavier"), ("Single-Leg Romanian Deadlift", "One leg, more balance"), ("Hyperextension", "On a machine")]),
"Step-Up": dict(
    slug="step-up", aka="box step-up",
    lead="The step-up is as simple as climbing one high stair, again and again. It trains the thighs and glutes one leg at a time and needs only a stable box, bench or step.",
    helpers=["Glutes", "Hamstrings"],
    worked="A higher box gives the glutes more, a lower one the front of the thigh.",
    mistakes=[
        ("Jumping off the lower foot", "Let the top leg do the lifting. Raise the toes of the lower foot before you go up."),
        ("Half the foot on the box", "Put the whole foot on it, heel included."),
        ("Falling back down", "Lower yourself for two seconds. The way down trains you too."),
    ],
    load="Choose a height where your thigh is no higher than level with the floor. Start with 10 per leg without weights, then hold dumbbells before you take a higher box.",
    qa=[
        ("How high should the box be?", "Knee height or a little lower is right for most people. If you have to lean far forward or push off to get up, it is too high."),
        ("Is it strength or cardio?", "It can be either. Slow with dumbbells it builds the legs. Without weight and at a quick pace, your heart rate climbs fast."),
    ],
    swaps=[("Reverse Lunge", "No box needed"), ("Dumbbell Forward Lunge", "With weights"), ("Bodyweight Squat", "Both legs together")]),
"Wall Sit": dict(
    slug="wall-sit", aka="wall squat hold",
    lead="In the wall sit you hold the bottom of a squat with your back against a wall. Nothing moves, but the front of your thighs will burn within half a minute.",
    helpers=["Glutes"],
    worked="Holding still trains the thighs mostly at this one angle. It is good for endurance; for bigger, stronger legs, add squats and lunges.",
    mistakes=[
        ("Sitting too high", "Your thighs should be level with the floor. If you can't hold that yet, start higher and go lower every week."),
        ("Hands on the thighs", "It takes weight off your legs. Cross your arms or let them hang."),
        ("Holding your breath", "Keep breathing evenly, above all when it gets hard."),
    ],
    load="Start with three holds of 20 to 30 seconds and add five seconds each time. After 60 to 90 seconds, hold a weight on your chest instead of going longer.",
    qa=[
        ("How long should I be able to hold a wall sit?", "30 seconds is a normal start and a minute is solid. Compare yourself only with your own last time, at the same depth."),
        ("Is the wall sit good for the knees?", "Many people find it comfortable, because nothing moves. If it hurts at a right angle, sit higher. For knee problems, ask a doctor or physiotherapist which exercises suit you."),
    ],
    swaps=[("Bodyweight Squat", "The moving version"), ("Leg Extension", "Front of the thighs on a machine"), ("Half Squat", "A shorter squat")]),
"Standing Calf Raise": dict(
    slug="standing-calf-raise", aka="calf raise",
    lead="The standing calf raise trains the big calf muscle with your own weight. A step makes all the difference: your heels can drop below your toes and stretch the calves at the bottom.",
    helpers=[],
    worked="With straight knees the larger, upper calf muscle does most of the work. The seated version, with bent knees, moves it to the muscle underneath.",
    mistakes=[
        ("Bouncing", "Hold the top for a second and the bottom for a second. Most people need fewer reps once they do."),
        ("Doing it on flat ground", "You lose the stretch. A stair is enough."),
        ("Rolling onto the outer toes", "Push through the big toe and keep your ankles straight."),
    ],
    load="Begin with both legs and 15 to 20 slow reps. When that is easy, do it on one leg, then hold a dumbbell in one hand and the rail with the other.",
    qa=[
        ("Why don't my calves grow?", "Part of it is inherited. Often the reps are also too short and too fast. Try slow reps with a full stretch two or three times a week for a couple of months."),
        ("Should I turn my toes in or out?", "Straight ahead is fine. Turning the feet changes little and can bother the knees and ankles."),
    ],
    swaps=[("Seated Calf Raise", "With bent knees"), ("Step-Up", "The whole leg"), ("Seated Leg Press", "Thighs and glutes on a machine")]),
"Seated Calf Raise": dict(
    slug="seated-calf-raise", aka=None,
    lead="The seated calf raise trains the calves with the knees bent. That brings in the soleus, the flat muscle under the big calf muscle, which works whenever you walk or run.",
    helpers=[],
    worked="Bent knees leave the upper calf muscle slack, so the soleus has to do more. For complete calves, do a standing version too.",
    mistakes=[
        ("Short reps", "Let the heels sink until you feel a stretch, then rise as high as you can."),
        ("Pad on the knees", "It belongs on the lower thighs, just above the knees."),
        ("Letting the weight bounce you up", "Pause at the bottom for a second. It gets a lot harder, and that is the point."),
    ],
    load="Start with about 20 kg (45 lb) on the machine and do 12 to 20 reps. Add weight only while your heels still go all the way down.",
    qa=[
        ("Seated or standing calf raise?", "If you do only one, do it standing: it trains more muscle. The seated one is a good second exercise."),
        ("Can I do it without a machine?", "Yes. Sit on a bench, put the balls of your feet on a step and rest a dumbbell on each thigh, just above the knee."),
    ],
    swaps=[("Standing Calf Raise", "With straight knees"), ("Seated Leg Press", "Thighs and glutes")]),
# Abs
"Plank": dict(
    slug="plank", aka="forearm plank",
    lead="The plank trains your stomach to keep your body straight, the job it does all day and in every heavy lift. All you need is a bit of floor.",
    helpers=["Glutes", "Shoulders", "Lower back"],
    worked="Your stomach holds the middle, the glutes and shoulders hold both ends. If you feel mostly your lower back, your hips have dropped.",
    mistakes=[
        ("Sagging hips", "Squeeze your glutes and pull your ribs toward your hips. When you can't hold that, the set is over."),
        ("Hips in the air", "It feels easier because it is. Make one straight line from head to heels."),
        ("Holding your breath", "Breathe slowly through the whole hold."),
    ],
    load="Start with three holds of 20 seconds. Once you can hold a clean minute, make it harder instead of longer: lift one leg, or move on to a side plank.",
    qa=[
        ("How long should I hold a plank?", "20 to 60 seconds with everything tight is enough. Holding for several minutes mostly trains your patience."),
        ("Does the plank burn belly fat?", "No exercise removes fat from one place. The plank makes your middle stronger; less body fat comes from what you eat and how much you move overall."),
    ],
    swaps=[("Side Plank", "The sides of your stomach"), ("High-to-Low Plank", "With movement, for the arms too"), ("Mountain Climber", "Faster, raises the heart rate")]),
"Side Plank": dict(
    slug="side-plank", main="sides of the stomach", aka=None,
    lead="The side plank trains the muscles along the sides of your stomach, the ones that stop you from tipping over when you carry something in one hand.",
    helpers=["Shoulders", "Glutes"],
    worked="The side facing the floor does the work. The hip on that side helps to hold you up.",
    mistakes=[
        ("Hips sinking", "Push the lower hip up toward the ceiling. When it drops, rest."),
        ("Elbow too far from the body", "Put it right under your shoulder, or the shoulder gets tired first."),
        ("Rolling forward", "Stack your shoulders and hips. Imagine a wall right behind your back."),
    ],
    load="Start with your knees bent and on the floor, 15 to 20 seconds per side. Then do it with straight legs. When 45 seconds is easy, lift the top leg.",
    qa=[
        ("My shoulder gives up before my stomach. What helps?", "Push the floor away with your forearm so you don't sink into the shoulder. Shorter holds and more of them also help in the first weeks."),
        ("Do side planks make the waist wider?", "Not in a way you would notice. Holding your own weight makes these muscles stronger, not bulky."),
    ],
    swaps=[("Plank", "The front of your stomach"), ("T-Plank Rotation", "With movement"), ("Dumbbell Side Bend", "The sides with a weight")]),
"Crunch": dict(
    slug="crunch", aka="ab crunch",
    lead="The crunch is a small movement: you lift your head and shoulders and curl your ribs toward your hips. Done slowly, it trains the front of the stomach better than many bigger exercises.",
    helpers=[],
    worked="The long muscle at the front of the stomach does the curling. Since your lower back stays down, your hips can't help as they do in a sit-up.",
    mistakes=[
        ("Pulling on the head", "Rest your fingertips behind your ears and look at the ceiling. The space under your chin should not get smaller."),
        ("Sitting up", "Only the shoulder blades leave the floor. Your lower back stays down."),
        ("Racing", "Breathe out on the way up, hold for a second, lower for two."),
    ],
    load="Ten slow reps with a pause are harder than thirty fast ones. When you can do three sets of 20, hold a light plate on your chest or go to a decline bench.",
    qa=[
        ("Crunch or sit-up?", "The crunch keeps the work in the stomach. The sit-up uses the front of the hips a lot too. For the abs alone, the crunch is the simpler choice."),
        ("Why does my neck hurt?", "Your head is probably doing the lifting. Cross your arms over your chest and keep your eyes on one point on the ceiling. Stop if it goes on."),
    ],
    swaps=[("Stability Ball Crunch", "A longer range"), ("Kneeling Cable Crunch", "With a weight you can adjust"), ("Bicycle Crunch", "With a turn, for the sides")]),
"Bicycle Crunch": dict(
    slug="bicycle-crunch", aka=None,
    lead="The bicycle crunch combines a crunch with a turn, so the front and the sides of the stomach work together. It looks fast, but it works best slowly.",
    helpers=["Front of the hips"],
    worked="The turn brings in the muscles along the sides. The straight leg makes the lower part of your stomach hold on.",
    mistakes=[
        ("Only the elbows move", "Bring your shoulder toward the knee. The elbow just follows."),
        ("Pedalling as fast as you can", "Take a full second for each side. Speed hides the work."),
        ("Lower back lifting", "Raise the straight leg a little higher until your back stays down."),
    ],
    load="Start with 8 to 10 per side. If you can do more than 20 per side, slow down and hold each turn for a second.",
    qa=[
        ("Does each side count as one rep?", "Plans differ. In a set of 20 it is usually 10 per side. The important thing is to count the same way every time."),
        ("Is it better than a normal crunch?", "It trains more muscles at once, but it is harder to do well. Learn the crunch first and add the turn when your neck stays relaxed."),
    ],
    swaps=[("Crunch", "Simpler, no turn"), ("Lying Bicycle", "Legs only"), ("Mountain Climber", "Faster, on your hands")]),
"Lying Leg Raise": dict(
    slug="leg-raise", aka="leg raise",
    lead="In the lying leg raise your stomach keeps your back on the floor while your legs go up and down. The lower the legs get, the harder that is.",
    helpers=["Front of the hips"],
    worked="The front of the hips lifts the legs, and the stomach holds the pelvis still. That is why a flat lower back matters more than how low you go.",
    mistakes=[
        ("Lower back coming off the floor", "Stop higher or bend your knees. Slide your hands under your hips if that helps."),
        ("Dropping the legs", "Take three seconds on the way down. That is where the stomach works most."),
        ("Pulling with the neck", "Leave your head on the floor and your shoulders relaxed."),
    ],
    load="Start with bent knees and 8 to 10 reps. Straighten your legs as you get stronger. When 15 straight-leg reps are easy, try raising your knees while hanging or resting on your forearms.",
    qa=[
        ("Do leg raises train the lower abs?", "The stomach muscle works along its whole length, but many people feel the lower part more here. Do both leg raises and crunches and you cover it all."),
        ("Why does my lower back hurt?", "Usually because it arches. Bend your knees and stop higher. If it still hurts, leave this one out and do planks."),
    ],
    swaps=[("Vertical Knee Raise", "Upright, on a stand"), ("Strict Toes-to-Bar", "Much harder"), ("Lying Bicycle", "One leg at a time")]),
"Mountain Climber": dict(
    slug="mountain-climber", aka=None,
    lead="The mountain climber is a plank with running legs. It trains your stomach and gets your heart rate up at the same time, so it fits short home workouts well.",
    helpers=["Shoulders", "Front of the hips", "Thighs"],
    worked="The stomach keeps the hips from bouncing, the shoulders carry you, the legs set the pace.",
    mistakes=[
        ("Hips rising with speed", "Slow down until they stay level with your shoulders."),
        ("Hands too far forward", "Keep them under your shoulders, so you can push the floor away."),
        ("Tiny steps", "Bring the knee under your chest every time."),
    ],
    load="Work by time: 20 seconds on, 20 to 40 seconds off, four to six rounds. Add time first, speed last.",
    qa=[
        ("Is it a stomach exercise or cardio?", "Both. Slow, it is a stomach exercise. Fast, your lungs give up first."),
        ("Can I do it more quietly at home?", "Yes. Step instead of jumping: bring one knee in, put the foot back, then the other. A slow climber is quiet and still hard on the stomach."),
    ],
    swaps=[("Slow Mountain Climber", "Quieter, more control"), ("Plank", "Without the running"), ("Plank Jack", "Feet jump out and in")]),
"Decline Sit-Up": dict(
    slug="decline-sit-up", aka="decline bench sit-up",
    lead="On a decline bench your head is lower than your hips, so you lift more of your own weight than in a sit-up on the floor. It is a simple way to make ab work harder.",
    helpers=["Front of the hips"],
    worked="With your feet hooked, the front of the hips helps a lot. Curl up piece by piece instead of keeping your back stiff, and the stomach does more.",
    mistakes=[
        ("Throwing yourself up", "No swing with the arms or head. Cross your arms on your chest if you tend to pull."),
        ("Dropping back", "Lower for three seconds and stop just before your back touches."),
        ("Bench too steep", "Start with the lowest setting. A steeper bench is the way to progress later."),
    ],
    load="Begin with 8 to 10 reps on the lowest setting. When you can do 15, make the bench one notch steeper or hold a light plate on your chest.",
    qa=[
        ("Is the decline sit-up bad for the back?", "Many healthy people do it without trouble. If your lower back complains, do crunches or planks instead: they work the stomach without bending your back so far."),
        ("How often can I train my abs?", "Two or three times a week is plenty. They need rest like any other muscle."),
    ],
    swaps=[("Crunch", "On the floor, easier"), ("Alternating Decline Sit-Up", "With a turn"), ("Kneeling Cable Crunch", "With adjustable weight")]),
}
