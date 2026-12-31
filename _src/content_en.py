"""The site's own English texts for exercise pages. The how-to steps and the key cue come from the app's approved texts
(see build.py); everything here is written for the site: lead, helper muscles, mistakes, weight advice, questions, swaps.

name → slug, aka (other common name or None), lead, helpers, mistakes [(what, fix)], load, qa [(question, answer)],
swaps [(exercise name, why)]
"""

EXERCISES = {
"Barbell Bench Press": dict(
    slug="barbell-bench-press", aka="flat bench press",
    lead="The bench press is the lift most people measure their upper body by. It trains the chest, with the triceps and the front of the shoulders helping, and it is easy to progress because the bar takes small plates.",
    helpers=["Triceps", "Front shoulders"],
    mistakes=[
        ("Elbows flared straight out", "Tuck them to about 45° from your body. The bar then touches your mid-chest, not your collarbones."),
        ("Bouncing the bar off your chest", "Touch lightly, stay tight for a moment, then press. If you can't, take some weight off."),
        ("Feet moving around", "Plant them before you unrack and keep pushing into the floor. A stable base makes the bar path steadier."),
    ],
    load="Start with the empty bar (20 kg or 45 lb) until the path feels the same on every rep. Then add 2.5 kg (5 lb) in total whenever you finish all your sets with a rep or two left.",
    qa=[
        ("How wide should I grip the bar?", "Slightly wider than your shoulders. A quick check: at the bottom, your forearms should be vertical when someone looks at you from your feet. If they lean in, go wider; if they lean out, go narrower."),
        ("Can I bench press without a spotter?", "Yes, inside a rack with the safety arms set just below chest height. Without safety arms or a spotter, stop two reps before you think you would fail, or use dumbbells."),
    ],
    swaps=[("Dumbbell Bench Press", "Each arm works on its own, so you have more freedom to adjust the movement"), ("Incline Barbell Bench Press", "Moves more of the work to the upper chest"), ("Push-Up", "The same pushing pattern with no equipment")]),
"Dumbbell Bench Press": dict(
    slug="dumbbell-bench-press", aka="flat dumbbell press",
    lead="The dumbbell bench press works the chest like the barbell version, but each arm has to do its own share. It needs no rack and no spotter, which makes it a good main chest exercise for training alone.",
    helpers=["Triceps", "Front shoulders"],
    mistakes=[
        ("Dumbbells drifting toward your face", "Lower them beside your mid-chest and press up over your shoulders."),
        ("One arm finishing first", "Press at the speed of your weaker arm. It catches up in a few weeks if the stronger one waits."),
        ("Struggling to get into position", "Sit with the dumbbells on your thighs and lie back while your knees push them up. Reverse it at the end of the set."),
    ],
    load="Expect the two dumbbells together to weigh less than your barbell bench press, because you also have to balance them. Dumbbells usually jump by 2 kg (5 lb) each, so add reps first and weight second.",
    qa=[
        ("Is the dumbbell bench press as good as the barbell?", "For building the chest, yes: both work well when the sets are hard. The barbell is easier to load heavy and progress in small steps; dumbbells are easier to do safely alone and show you a weaker side."),
        ("How low should the dumbbells go?", "Until your upper arms are level with your chest or slightly below, as long as your shoulders stay on the bench. Go only as deep as you can control."),
    ],
    swaps=[("Barbell Bench Press", "Easier to load heavy and add small steps"), ("Incline Dumbbell Press", "The same dumbbells, more upper chest"), ("Push-Up", "When you have no bench")]),
"Incline Dumbbell Press": dict(
    slug="incline-dumbbell-press", aka=None,
    lead="Raising the bench turns the dumbbell press into an upper chest exercise. The front of the shoulders helps more than on a flat bench, so the angle you choose matters.",
    helpers=["Front shoulders", "Triceps"],
    mistakes=[
        ("Setting the bench too steep", "Above about 45° it becomes a shoulder press. Start at 30°, which is often the first or second notch."),
        ("Arching to turn it into a flat press", "Keep your hips down and your back on the pad. If you have to arch, the dumbbells are too heavy."),
        ("Banging the dumbbells together at the top", "Stop just before they touch. Banging them takes the tension off your chest and can throw off your balance."),
    ],
    load="Most people press less here than on a flat bench. Begin with the pair one or two steps lighter and see if you can do 10 to 12 clean reps.",
    qa=[
        ("What is the best angle for the incline dumbbell press?", "Between 30° and 45°. Lower angles keep more work on the chest; higher ones shift it to the shoulders."),
        ("Should I do incline or flat first?", "Do first what you want to improve most, while you are fresh. If you have no preference, start with the flat press, because it uses the heavier weight."),
    ],
    swaps=[("Incline Barbell Bench Press", "The same angle with a bar, for heavier sets"), ("Incline Cable Fly", "Upper chest without tired triceps"), ("Dumbbell Bench Press", "If your bench doesn't tilt")]),
"Dumbbell Fly": dict(
    slug="dumbbell-fly", aka="dumbbell chest fly",
    lead="The dumbbell fly trains the chest without much help from the triceps. It is a finishing exercise: lighter weight, slow lowering, and a clear stretch at the bottom.",
    helpers=["Front shoulders"],
    mistakes=[
        ("Bending the elbows more on the way up", "That turns the fly into a press. Fix the bend before the first rep and keep it, as if you were hugging a barrel."),
        ("Going too deep", "Stop when your elbows reach about shoulder level. More depth adds strain on the shoulders, not more work for the chest."),
        ("Using pressing weights", "Take roughly half of what you press, or less, and slow down."),
    ],
    load="Choose a pair you can lower for three full seconds on every rep. When you reach 15 slow reps in every set, move up one step.",
    qa=[
        ("Fly or press: which is better for the chest?", "The press, if you do only one, because you can load it more and progress for longer. The fly is a useful second or third exercise when your triceps are already tired."),
        ("Why do I feel it in my shoulders?", "Usually the dumbbells are too heavy, too low or too close to your head. Go lighter, keep them in line with your mid-chest and stop at shoulder level. If it hurts rather than feels tired, stop."),
    ],
    swaps=[("Cable Chest Fly", "Keeps the tension at the top, where dumbbells lose it"), ("Pec Deck", "The same motion with nothing to balance"), ("Incline Dumbbell Fly", "The fly for the upper chest")]),
"Pec Deck": dict(
    slug="pec-deck", aka="butterfly machine",
    lead="The pec deck guides your arms through the fly motion, so you can focus on the chest and nothing else. It is one of the easiest chest exercises to learn and one of the safest to do until you are truly tired.",
    helpers=["Front shoulders"],
    mistakes=[
        ("Seat too low or too high", "Your upper arms should be level with your shoulders. Move the seat, not your shoulders."),
        ("Pushing with your hands", "Press your forearms into the pads and let your hands rest. The work moves from the arms to the chest."),
        ("Letting the pads fly back", "Take two or three seconds to open. The way back is half of the exercise."),
    ],
    load="Set a weight you can hold for a full second with the pads together. Machines differ a lot, so compare your numbers only on the same machine.",
    qa=[
        ("Is the pec deck enough for the chest?", "It trains the chest well, but it leaves out the triceps and the skill of pressing. Pair it with one press and you have a complete chest session."),
        ("Pec deck or cable fly?", "The pec deck is simpler and steadier. Cables let you change the angle from low to high. Take the one that is free: the difference in results is small."),
    ],
    swaps=[("Machine Chest Fly", "Handles instead of pads, arms almost straight"), ("Cable Chest Fly", "Free path and adjustable height"), ("Dumbbell Fly", "The same motion at home")]),
"Push-Up": dict(
    slug="push-up", aka="press-up",
    lead="The push-up trains the chest, triceps and shoulders while your stomach and glutes keep your body straight. You can make it easier or harder in seconds, so it fits both a first workout and a hard finisher.",
    helpers=["Triceps", "Front shoulders", "Abs"],
    mistakes=[
        ("Hips sagging", "Squeeze your glutes and pull your ribs down before the first rep. When your hips drop, the set is over."),
        ("Half reps", "Lower until your chest is a fist away from the floor. Ten full reps beat twenty short ones."),
        ("Elbows straight out to the sides", "Turn your hands slightly outward and keep your elbows at about 45°."),
    ],
    load="There is no weight to add, so change the angle. Hands on a bench make it easier, feet on a bench make it harder. When you can do 20 clean reps, move to a harder version instead of adding more.",
    qa=[
        ("What if I can't do one push-up?", "Start with your hands on a wall, then a table, then a bench. Each step moves more of your weight onto your arms. When you can do 12 to 15 on a bench, try the floor."),
        ("Can I do push-ups every day?", "Easy sets, yes. If you go close to your limit, give the same muscles a day or two before the next hard session."),
    ],
    swaps=[("Wall Push-Up", "The easiest start"), ("Wide Push-Up", "A little more chest, a little less triceps"), ("Dumbbell Bench Press", "When you want to add weight")]),
"Deadlift": dict(
    slug="deadlift", aka="conventional deadlift",
    lead="The deadlift is the simplest heavy lift: pick the bar up from the floor and stand tall. It trains the whole back side of the body, from the hamstrings and glutes to the upper back and grip.",
    helpers=["Glutes", "Hamstrings", "Grip"],
    mistakes=[
        ("Bar too far from your legs", "Set it over the middle of your feet, about 2 to 3 cm from your shins, and keep it touching or nearly touching your legs."),
        ("Yanking the bar", "Pull until you feel the bar's weight in your hands, then push the floor away. The bar should leave the floor without a jerk."),
        ("Leaning back at the top", "Standing straight is the end of the rep. Squeeze your glutes and stop there."),
    ],
    load="Plates of normal size put the bar at the right height. If you can't lift that much yet, raise lighter plates on blocks. Deadlifts tire you more than most lifts, so few people need more than 3 to 5 hard sets a week.",
    qa=[
        ("Deadlift or Romanian deadlift?", "The deadlift starts on the floor and uses the legs more, so you lift more weight. The Romanian deadlift starts standing, stays off the floor and puts more of the work on the hamstrings. Many plans use both on different days."),
        ("Do I need a belt or straps?", "Not to start. Learn to hold your breath and tighten your stomach first. Straps make sense later, when your grip gives up before your back and legs."),
    ],
    swaps=[("Barbell Romanian Deadlift", "More hamstrings, less weight"), ("Hyperextension", "Lower back and glutes without a bar"), ("Good Morning", "The hip movement with the bar on your back")]),
"Bent-Over Barbell Row": dict(
    slug="bent-over-barbell-row", aka="barbell row",
    lead="The barbell row builds the middle of the back and balances all the pressing in a normal program. Your lower back and legs hold the position while your back pulls.",
    helpers=["Biceps", "Rear shoulders", "Lower back"],
    mistakes=[
        ("Standing up a little more on each rep", "Keep your torso at about 45° from the first rep to the last. Film a set from the side; most people don't notice it."),
        ("Pulling to the upper chest", "Aim for the lower chest and lead with your elbows. The lats can do their part and your shoulders stay down."),
        ("Rounding the back to reach the bar", "Bend your knees a bit more, or raise the bar on blocks or the rack."),
    ],
    load="If you can't pause for a moment with the bar at your chest, the weight is moving you. A good first goal is to row the weight you bench press for the same reps.",
    qa=[
        ("Overhand or underhand grip?", "Overhand works the upper back a little more and spares the biceps. Underhand lets the biceps help, so you can lift slightly more. Choose one and keep it for a few weeks so your numbers mean something."),
        ("My lower back gets tired first. What now?", "Do rows before deadlifts, not after, or switch to a one-arm dumbbell row or a cable row, where your back is supported or upright."),
    ],
    swaps=[("One-Arm Dumbbell Row", "The bench supports your back"), ("Seated Cable Row", "Upright, so the lower back rests"), ("T-Bar Row", "A steadier path with the same lean")]),
"One-Arm Dumbbell Row": dict(
    slug="one-arm-dumbbell-row", aka="single-arm dumbbell row",
    lead="With one hand and one knee on a bench, your lower back can relax and the lats do the pulling. It is the easiest free weight row to learn and works well at home.",
    helpers=["Biceps", "Rear shoulders"],
    mistakes=[
        ("Turning your chest toward the ceiling", "Keep both shoulders level. A small turn is fine, a big one means the dumbbell is too heavy."),
        ("Pulling straight up to the shoulder", "Pull back toward your hip, like starting a lawn mower. You will feel it lower in your back."),
        ("Rushing the way down", "Let your arm straighten fully and your shoulder blade slide forward before the next rep."),
    ],
    load="You can usually row more than you expect because only one side works at a time. Start with your weaker arm and match its reps with the stronger one.",
    qa=[
        ("Can I do it without a bench?", "Yes. Lean on a sturdy chair, a table or the edge of a sofa with your free hand and step the opposite leg back."),
        ("Which arm should go first?", "The weaker one, while you are fresh. Then do the same number of reps with the other arm, even if you could do more."),
    ],
    swaps=[("Bent-Over Barbell Row", "Both arms at once, heavier"), ("Seated Cable Row", "Constant tension on a machine"), ("Wide-Grip Lat Pulldown", "Pulls from above instead of from below")]),
"Wide-Grip Lat Pulldown": dict(
    slug="lat-pulldown", aka="lat pulldown",
    lead="The lat pulldown trains the same muscles as a pull-up, but you choose the weight. That makes it the best way to build a wide back before you can do pull-ups, and a good extra after you can.",
    helpers=["Biceps", "Rear shoulders"],
    mistakes=[
        ("Leaning far back", "A slight lean is enough. If you lean more with every rep, you are rowing, not pulling down."),
        ("Pulling with your arms", "Think of your hands as hooks and drive your elbows toward your back pockets."),
        ("Letting the stack pull you up", "Take two seconds on the way up and reach fully straight arms without lifting off the seat."),
    ],
    load="Pick a weight that lets the bar reach your upper chest on every rep. When the last two reps stop at your chin, stay at that weight until they don't.",
    qa=[
        ("Wide or narrow grip?", "Both train the lats. A grip a bit wider than your shoulders suits most people; a close grip gives a longer movement and more help from the biceps. Very wide grips only shorten the movement."),
        ("Behind the neck or in front?", "In front is the better default: it is just as effective and easier on the shoulders."),
    ],
    swaps=[("Wide-Grip Pull-Up", "The bodyweight version"), ("Close-Grip Lat Pulldown", "Longer movement, more biceps"), ("Straight-Arm Pulldown", "Lats with no help from the arms")]),
"Seated Cable Row": dict(
    slug="seated-cable-row", aka="cable row",
    lead="The seated cable row works the middle of the back with steady tension from start to finish. You sit upright, so your lower back gets tired later than in a barbell row.",
    helpers=["Biceps", "Rear shoulders"],
    mistakes=[
        ("Rocking back and forth", "Your torso stays upright and your arms move. If you have to rock, take one plate off the stack."),
        ("Shrugging at the end of the pull", "Pull the handle to your belly and keep your shoulders away from your ears."),
        ("Cutting the stretch short", "Let your shoulder blades slide forward at the end, but keep your back tall."),
    ],
    load="Hold the handle at your belly for one second. If you can't, go lighter. Cable stacks differ between gyms, so expect your number to change on another machine.",
    qa=[
        ("Which handle is best?", "The close grip is the easiest to start with and works the middle back and lats. A wide bar moves more work to the upper back and rear shoulders. Changing the handle every few weeks is an easy way to vary the exercise."),
        ("Cable row or barbell row?", "The barbell row trains more of the body at once. The cable row lets you concentrate on your back when your legs and lower back are already tired. In one session, do the barbell row first."),
    ],
    swaps=[("Wide-Grip Seated Cable Row", "More upper back"), ("Plate-Loaded Row", "A machine row with free weights on it"), ("One-Arm Dumbbell Row", "If you have no cable machine")]),
"T-Bar Row": dict(
    slug="t-bar-row", aka=None,
    lead="One end of the bar stays on the floor, so the T-bar row is steadier than a barbell row and easy to load. It is a strong choice for a thicker middle back.",
    helpers=["Biceps", "Rear shoulders", "Lower back"],
    mistakes=[
        ("Jerking the first rep", "Tighten your back, take the weight, then pull. Every rep should look like the first one."),
        ("Standing almost upright", "Lean forward with a flat back. The more upright you are, the more it turns into a shrug."),
        ("Large plates that hit your chest", "Use smaller plates, for example 10 kg (25 lb), so you can pull all the way."),
    ],
    load="Only part of the weight is in your hands, because the floor carries the other end. Don't compare it with your barbell row; compare it with your last T-bar row.",
    qa=[
        ("Can I do it without a T-bar machine?", "Yes. Put one end of a normal bar into a corner, with a towel around it, load the other end and use a close-grip handle under the bar."),
        ("What does it train that a barbell row doesn't?", "Mostly the same muscles. The fixed path and close grip make it easier to go heavy while staying in position."),
    ],
    swaps=[("Bent-Over Barbell Row", "The free version"), ("Plate-Loaded Row", "Similar path, chest supported"), ("Seated Cable Row", "Easier on the lower back")]),
"Straight-Arm Pulldown": dict(
    slug="straight-arm-pulldown", aka="lat pushdown",
    lead="Your arms stay straight, so the biceps can't take over and the lats do nearly all the work. Use it to learn what your lats feel like, or to finish a back workout.",
    helpers=["Triceps", "Abs"],
    mistakes=[
        ("Bending the elbows", "Then it becomes a triceps pushdown. Keep the same small bend from top to bottom."),
        ("Using your body weight", "Stand still, with a slight lean from the hips. Only your arms move."),
        ("Stopping too high", "Bring the bar all the way to your thighs and hold it there for a moment."),
    ],
    load="It is a light exercise by nature. If your torso moves, drop a plate. Sets of 12 to 15 slow reps work better here than heavy sets of 6.",
    qa=[
        ("Before or after pulldowns?", "Before, with light weight, if you struggle to feel your lats. After, if you want extra work for the back without tiring your arms."),
        ("Bar or rope?", "The rope lets your hands pass your thighs, so the movement is slightly longer. The bar is easier to control. Both are fine."),
    ],
    swaps=[("Dumbbell Pullover", "A similar arc on a bench"), ("Wide-Grip Lat Pulldown", "When you want to use more weight"), ("Close-Grip Lat Pulldown", "Lats with help from the biceps")]),
"Barbell Back Squat": dict(
    slug="barbell-back-squat", aka="barbell squat",
    lead="The back squat trains the thighs and glutes and asks the rest of the body to stay strong under the bar. It takes some practice, and few exercises give more back for the time.",
    helpers=["Glutes", "Lower back", "Abs"],
    mistakes=[
        ("Heels coming up", "Keep the weight over the middle of your foot. If your ankles are stiff, put small plates under your heels or wear shoes with a raised heel."),
        ("Knees falling inward", "Push them out in line with your toes, especially on the way up. Lower the weight until you can."),
        ("Turning every rep into a good morning", "If your hips shoot up first, the bar is too heavy or your chest is dropping. Stand up with chest and hips together."),
    ],
    load="Learn the movement with your own weight, then with the empty bar. Add 2.5 to 5 kg (5 to 10 lb) a session at first; small regular steps carry a beginner for months.",
    qa=[
        ("How deep should I squat?", "Until your hips are just below your knees, if you can keep your back flat. If your lower back rounds before that, stop a little higher and work on depth with light weight."),
        ("Where should the bar sit?", "On the muscles of your upper back, never on your neck bones. If it presses on your neck, squeeze your shoulder blades together and move it slightly lower."),
    ],
    swaps=[("Barbell Front Squat", "More upright, more front thigh"), ("Hack Squat", "The machine holds your back"), ("Dumbbell Squat", "At home, without a rack")]),
"Barbell Front Squat": dict(
    slug="barbell-front-squat", aka="front squat",
    lead="Holding the bar in front keeps your body upright and moves the work to the front of the thighs. It also shows bad technique at once: if you lean forward, the bar rolls.",
    helpers=["Glutes", "Upper back", "Abs"],
    mistakes=[
        ("Elbows dropping", "Lift them on the way up, as if someone pulled them with a string. The bar stays on your shoulders by itself."),
        ("Holding the bar with your hands", "The shoulders carry it. Your crossed arms only stop it from rolling."),
        ("Leaning forward out of the bottom", "Go lighter and pause for one second at the bottom with your chest up."),
    ],
    load="Many lifters use about 70 to 85% of their back squat. If you are far below that, the upper back or the arm position is the limit, not your legs.",
    qa=[
        ("Front squat or back squat?", "The back squat lets you lift more and works the glutes and hips harder. The front squat is more upright and works the front of the thighs harder with less weight. If you train legs twice a week, do one of each."),
        ("Is the crossed-arm grip OK?", "Yes. It needs far less wrist flexibility than the weightlifting grip. Keep your elbows high and level."),
    ],
    swaps=[("Barbell Back Squat", "Heavier, more glutes"), ("Hack Squat", "Front thighs with your back supported"), ("Leg Extension", "Only the front thighs, no balance")]),
"Barbell Romanian Deadlift": dict(
    slug="romanian-deadlift", aka="RDL",
    lead="The Romanian deadlift, or RDL, trains the hamstrings and glutes by pushing the hips back, not by bending the knees. You start standing and the bar never touches the floor.",
    helpers=["Glutes", "Lower back", "Grip"],
    mistakes=[
        ("Squatting the weight down", "Your knees bend a little at the start and then stay there. Imagine closing a car door with your hips."),
        ("Going lower than your hamstrings allow", "Stop when your hips stop moving back, usually around mid-shin. Below that, only your back bends."),
        ("Bar drifting forward", "Let it slide along your legs the whole way. A gap of a few centimeters makes it much harder on your back."),
    ],
    load="Start with about half of your deadlift, or with the empty bar if you don't deadlift. Slow lowering counts more than weight: two to three seconds down on every rep.",
    qa=[
        ("RDL or normal deadlift?", "The normal deadlift starts on the floor with more knee bend, so the legs help more and the weight is higher. The RDL keeps the knees almost still and loads the hamstrings through a long stretch. For the back of the thighs, choose the RDL."),
        ("Barbell or dumbbells?", "Dumbbells are easier to learn with and fine for home. The bar is better once the dumbbells get too heavy to hold."),
    ],
    swaps=[("Dumbbell Romanian Deadlift", "Easier to learn, good at home"), ("Smith Machine Romanian Deadlift", "A fixed path"), ("Prone Leg Curl", "Hamstrings without the lower back")]),
"Hack Squat": dict(
    slug="hack-squat", aka="machine hack squat",
    lead="The hack squat lets you squat hard without balancing a bar. Your back rests on a pad, so the front of the thighs gives out first, which is what you want.",
    helpers=["Glutes"],
    mistakes=[
        ("Heels lifting", "Move your feet a few centimeters higher on the platform."),
        ("Lower back peeling off the pad", "Go only as deep as you can with your whole back on the pad."),
        ("Snapping the knees straight at the top", "Stop just short of locking out and start the next rep."),
    ],
    load="The sled itself can weigh 30 to 50 kg (65 to 110 lb), so try it empty first. Compare numbers only on the same machine.",
    qa=[
        ("Where should I put my feet?", "Slightly above the middle of the platform, a little wider than your shoulders. Lower and closer works the front thighs more but bends the knees more; higher moves the work to the glutes."),
        ("Can the hack squat replace the barbell squat?", "For bigger thighs, yes. For learning to lift a free weight, no. Beginners who find the bar scary can start here and learn the squat later."),
    ],
    swaps=[("Seated Leg Press", "Sitting, usually with more weight"), ("Smith Machine Deep Squat", "A similar path in the Smith machine"), ("Barbell Front Squat", "The free weight version for front thighs")]),
"Seated Leg Press": dict(
    slug="leg-press", aka="leg press",
    lead="The leg press trains the thighs and glutes with your back supported, so you can push hard without worrying about balance. How you place your feet decides which muscles work most.",
    helpers=["Glutes"],
    mistakes=[
        ("Hips curling off the seat", "You went too deep for your flexibility. Stop where your lower back is still flat on the pad."),
        ("Locking the knees", "Keep a small bend at the top. The muscles stay under tension and the joints stay out of it."),
        ("Tiny reps with a huge weight", "Bend your knees to at least 90°. Half the weight with full reps does more."),
    ],
    load="People press far more than they squat, so don't compare the two. Start light enough for 15 full reps, then add weight in small steps.",
    qa=[
        ("Where should I put my feet?", "Middle and shoulder width: thighs and glutes together. Higher: more glutes and hamstrings. Lower: more front thighs. Wide: more inner thighs. Narrow: more outer front thighs. The changes are small, so start in the middle."),
        ("Is the leg press enough for legs?", "Add one exercise for the back of the thighs, such as a leg curl or a Romanian deadlift. The leg press covers the front of the thighs and the glutes well."),
    ],
    swaps=[("Hack Squat", "Standing, more front thigh"), ("Wide-Stance Leg Press", "More inner thigh"), ("Narrow-Stance Leg Press", "More front thigh")]),
"Leg Extension": dict(
    slug="leg-extension", aka="quad extension",
    lead="The leg extension works only the front of the thighs. It can't replace squats, but it adds hard, simple work for the quads when the rest of your body is already tired.",
    helpers=[],
    mistakes=[
        ("Knees not lined up with the machine", "Set the backrest so your knees are level with the machine's turning point, which is often marked."),
        ("Kicking the weight up", "Take one second up, hold briefly, two to three seconds down."),
        ("Lifting off the seat", "Hold the handles and pull yourself down. If your hips rise, go lighter."),
    ],
    load="Use sets of 12 to 20. Heavy sets of 5 make little sense on this machine. You should be able to hold the top position for a second on every rep.",
    qa=[
        ("Is the leg extension bad for the knees?", "For most people with healthy knees, no, with moderate weight and slow reps. If your knees hurt during it, choose another exercise and ask a doctor or a physiotherapist."),
        ("Before or after squats?", "After. Tired quads make heavy squats less steady. One or two light sets before squats are fine as a warm-up."),
    ],
    swaps=[("Hack Squat", "Front thighs and glutes, back supported"), ("Barbell Front Squat", "Front thighs plus the whole body"), ("Wall Sit", "Front thighs at home")]),
"Prone Leg Curl": dict(
    slug="lying-leg-curl", aka="lying leg curl",
    lead="The lying leg curl trains the hamstrings by bending the knees, something squats and deadlifts hardly do. One leg curl a week makes a leg program much more complete.",
    helpers=["Calves"],
    mistakes=[
        ("Hips rising off the bench", "Press them down before you curl. If they still rise, the weight is too heavy."),
        ("Pad in the wrong place", "It belongs just above your heels, not on your calves."),
        ("Dropping the weight", "Lower for two to three seconds. The hamstrings respond well to the slow part."),
    ],
    load="Hamstrings are usually weaker here than you expect. Start light, aim for 10 to 15 reps, and add the smallest plate the stack has.",
    qa=[
        ("Lying or seated leg curl?", "Both work. In the seated version the hamstrings are stretched more, which may help them grow a little better. Use the machine your gym has."),
        ("Do I need leg curls if I do Romanian deadlifts?", "It helps. The RDL trains the hamstrings at the hip, the leg curl at the knee. Together they cover the whole muscle."),
    ],
    swaps=[("Barbell Romanian Deadlift", "Hamstrings from the hip"), ("Dumbbell Romanian Deadlift", "For home"), ("Hyperextension", "Hamstrings, glutes and lower back")]),
"Barbell Overhead Press": dict(
    slug="barbell-overhead-press", aka="military press",
    lead="The overhead press is the main strength exercise for the shoulders. You press a bar from your shoulders to over your head while your stomach and glutes keep you steady.",
    helpers=["Triceps", "Upper chest", "Abs"],
    mistakes=[
        ("Leaning back", "Squeeze your glutes and tighten your stomach. If you still lean, the weight is too heavy."),
        ("Pressing around your head", "Move your head back slightly, press straight up, then bring your head back under the bar."),
        ("Helping with the legs", "That is a push press, a different exercise. Keep your knees straight."),
    ],
    load="This lift grows slowly. Many people press about 60 to 65% of their bench press. Use the smallest plates you can find: 1 kg (2.5 lb) in total is real progress here.",
    qa=[
        ("Standing or seated?", "Standing trains the whole body and needs less weight. Seated with a back support lets the shoulders work harder. Start standing with a light bar to learn the path."),
        ("Why is my overhead press stuck?", "The muscles are small, so 2.5 kg jumps are big. Add a rep per set each week, then a small plate, and train the press twice a week."),
    ],
    swaps=[("Seated Dumbbell Shoulder Press", "Back supported, each arm on its own"), ("Smith Machine Shoulder Press", "A fixed path"), ("Standing Dumbbell Shoulder Press", "The same movement at home")]),
"Dumbbell Lateral Raise": dict(
    slug="dumbbell-lateral-raise", aka="side raise",
    lead="The lateral raise trains the side of the shoulders, the part that makes them look wider and that presses hardly reach. Light dumbbells and clean reps work best.",
    helpers=["Upper back"],
    mistakes=[
        ("Swinging the dumbbells up", "Start each rep from a dead stop. If you need a swing, take the lighter pair."),
        ("Shrugging", "Push your hands out toward the walls, not up toward the ceiling. Your neck stays relaxed."),
        ("Lifting too high", "Shoulder height is enough. Above that, other muscles take over."),
    ],
    load="Choose a pair you can hold at the top for one second. Many strong lifters use only 8 to 12 kg (17.5 to 25 lb) here. Add reps up to 20 before you add weight.",
    qa=[
        ("How often can I do lateral raises?", "Two or three times a week works well, because light dumbbells don't tire you much. Three to four sets each time is plenty."),
        ("Dumbbells or cable?", "Dumbbells are hardest at the top and easy at the bottom. A cable pulls all the way. Doing one on some days and the other on the rest covers both."),
    ],
    swaps=[("One-Arm Cable Lateral Raise", "Tension from the first centimeter"), ("Machine Lateral Raise", "No swinging possible"), ("Dumbbell Upright Row", "Side shoulders plus upper back")]),
"Face Pull": dict(
    slug="face-pull", aka="cable face pull",
    lead="Face pulls train the rear shoulders and the upper back, the parts that pressing leaves out. This version starts from the low pulley, so you pull the rope up to your face.",
    helpers=["Upper back", "Biceps"],
    mistakes=[
        ("Going heavy and leaning back", "It is a light exercise. Stand upright and choose a weight you can stop at your face."),
        ("Elbows low", "Keep them higher than your hands. Low elbows turn it into a row."),
        ("Ending with the rope in one piece", "Pull the ends apart as they come to your face. That last part is what the rear shoulders work for."),
    ],
    load="Sets of 15 to 20 with a one-second hold. If you can't pause at your face, take a plate off.",
    qa=[
        ("High or low pulley?", "The usual version uses a high or face-height pulley and pulls toward you. From the low pulley you also lift against gravity, so the side of the shoulders and the upper back help more. Both train the rear shoulders."),
        ("When should I do face pulls?", "At the end of a back or shoulder day, or between pressing sets. Two sessions of three sets a week balance a lot of bench pressing."),
    ],
    swaps=[("Reverse Pec Deck", "Rear shoulders on a machine"), ("Bent-Over Lateral Raise", "With dumbbells, also at home"), ("Wide-Grip Seated Cable Row", "More weight, more upper back")]),
"Reverse Pec Deck": dict(
    slug="reverse-pec-deck", aka="rear delt fly machine",
    lead="The reverse pec deck trains the back of the shoulders with your chest on a pad, so you can't cheat with your body. It is the simplest way to give the rear shoulders their own work.",
    helpers=["Upper back"],
    mistakes=[
        ("Bending the arms and rowing", "Keep them almost straight and move your hands out, not back."),
        ("Seat at the wrong height", "The handles should be level with your shoulders. Too low and your back takes over."),
        ("Throwing the handles back", "Take a second to open, hold briefly, two seconds to return."),
    ],
    load="The rear shoulders are small, so use a light setting and 12 to 20 reps. If your chest lifts off the pad, it is too heavy.",
    qa=[
        ("Should my palms face down or in?", "Try both. Palms facing each other feels easier on the shoulders for many people; palms down can make the rear shoulders easier to feel."),
        ("Shoulder day or back day?", "Either. The rear shoulders work in every row, so the end of a back session is a natural place. On shoulder day, do it after presses and lateral raises."),
    ],
    swaps=[("Face Pull", "Rear shoulders on a cable"), ("Seated Bent-Over Lateral Raise", "With dumbbells"), ("Bent-Over Lateral Raise", "With dumbbells, no bench")]),
"Hammer Curl": dict(
    slug="hammer-curl", aka="neutral-grip curl",
    lead="In a hammer curl your palms face each other, so the forearms and the muscle under the biceps work more. It makes the whole arm look thicker and is often easier on the wrists than a normal curl.",
    helpers=["Forearms"],
    mistakes=[
        ("Elbows moving forward", "Keep them by your sides. When they travel, the shoulders lift the weight."),
        ("Swinging from the hips", "Stand with your back against a wall for one set. You will find your honest weight."),
        ("Bending the wrists", "Keep the dumbbell in line with your forearm, like holding a hammer."),
    ],
    load="Most people can use the same dumbbells as for normal curls or one step heavier. Stay at 8 to 15 reps and add a rep before you add weight.",
    qa=[
        ("Hammer curl or biceps curl?", "Normal curls with palms up work the biceps most. Hammer curls share the work with the forearms. For complete arms do both, for example three sets of each."),
        ("Both arms together or one at a time?", "Together saves time. One at a time lets you concentrate and lift slightly more. The result is about the same."),
    ],
    swaps=[("Dumbbell Curl", "Palms up, more biceps"), ("Reverse-Grip Cable Curl", "Palms down, more forearms"), ("Concentration Curl", "One arm, no swinging")]),
"Barbell Preacher Curl": dict(
    slug="preacher-curl", aka="preacher curl",
    lead="The pad of the preacher bench holds your upper arms still, so the biceps has to do the lifting. It is a strict curl: less weight, no swinging.",
    helpers=["Forearms"],
    mistakes=[
        ("Letting the bar drop at the bottom", "The bottom is the hardest point here. Lower slowly and stop with a slight bend in your arms."),
        ("Shoulders coming off the pad", "Set the seat so your armpits rest at the top of the pad."),
        ("Going too heavy too soon", "Use less than for standing curls. Warm up with one or two light sets."),
    ],
    load="Expect noticeably less than your standing barbell curl. An EZ bar is easier on the wrists. Work with 8 to 15 slow reps.",
    qa=[
        ("Straight bar or EZ bar?", "The EZ bar turns your hands in slightly, which most wrists prefer. The straight bar turns the palms fully up. Take the one that feels comfortable for a whole set."),
        ("Preacher curl or concentration curl?", "Both stop you from swinging. The preacher curl trains both arms at once and is hardest at the bottom; the concentration curl trains one arm and needs only a dumbbell."),
    ],
    swaps=[("One-Arm Dumbbell Preacher Curl", "One arm at a time"), ("Machine Biceps Curl", "The same support, simpler"), ("Concentration Curl", "At home with one dumbbell")]),
"Skull Crusher": dict(
    slug="skull-crusher", aka="lying triceps extension",
    lead="Despite the name, the skull crusher is a calm, controlled exercise. Lying on a bench, you bend only your elbows, and the triceps do all the work.",
    helpers=["Forearms"],
    mistakes=[
        ("Elbows opening to the sides", "Keep them shoulder width apart and pointing at the ceiling."),
        ("Turning it into a press", "Your upper arms stay still. If they move, the chest and shoulders are helping."),
        ("Lowering too fast", "Take two to three seconds and stop just above your forehead."),
    ],
    load="Start with an empty EZ bar. Ten to fifteen slow reps are kinder to your elbows than heavy sets of five.",
    qa=[
        ("My elbows hurt. What can I change?", "First stop and rest them. Then try a lighter weight, an EZ bar instead of a straight one, or rope pushdowns. If the pain stays, see a doctor or a physiotherapist."),
        ("To the forehead or behind the head?", "To just above the forehead is easier to control. Lowering slightly behind the head stretches the triceps more; try it once you know the exercise."),
    ],
    swaps=[("Rope Pushdown", "Standing, easier on the elbows"), ("Lying Dumbbell Extension", "The same movement with dumbbells"), ("Close-Grip Bench Press", "Heavier, with help from the chest")]),
"Rope Pushdown": dict(
    slug="rope-pushdown", aka="triceps rope pushdown",
    lead="The rope pushdown is the easiest triceps exercise to learn and to feel. The rope lets your hands move apart at the bottom, which gives a strong finish to every rep.",
    helpers=["Forearms"],
    mistakes=[
        ("Elbows sliding forward", "Pin them to your sides. If they move, your shoulders and body weight are pushing."),
        ("Leaning over the rope", "Stand upright, a small step from the machine."),
        ("Stopping before your arms are straight", "Finish the rep and pull the ends apart. The last few centimeters are the hardest and the most useful."),
    ],
    load="Pick a weight you can hold for a second with straight arms. Sets of 12 to 20 work well, and small drops in weight make it easy to keep going when you are tired.",
    qa=[
        ("Rope or straight bar?", "The bar lets you use more weight. The rope gives a longer finish and is easier on the wrists. Both build the triceps; change them every few weeks if you like variety."),
        ("Is it enough for the triceps?", "Together with presses, often yes. If the triceps are a priority, add an exercise with the arms overhead or a skull crusher, which stretches them more."),
    ],
    swaps=[("Straight-Bar Pushdown", "A bit heavier"), ("Skull Crusher", "Lying down, more stretch"), ("Bench Dip", "At home")]),
}
