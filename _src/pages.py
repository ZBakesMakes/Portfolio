"""Page content for the portfolio. Edit text here, then run build.py."""

def fig(src, alt, cap="", cls=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="{cls}"><a href="img/{src}" target="_blank" rel="noopener"><img src="img/{src}" alt="{alt}" loading="lazy"></a>{c}</figure>'

def figs(items, cls=""):
    return f'<div class="figs {cls}">' + "".join(fig(*it) for it in items) + "</div>"

def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def nums(items):
    return '<div class="numbers">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items) + "</div>"

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def skills(items):
    return '<ul class="skills">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def video(yt, title):
    return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{yt}" title="{title}" loading="lazy" '
            'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>')

# --------------------------------------------------------------------------------------------
PROJECTS = {}
PROJECT_ORDER = ["gait-tracker", "robot-arm", "pcb", "keychain", "jam-on", "medical-product-design", "bridge", "vital-wear"]

PROJECTS["gait-tracker"] = dict(
    slug="gait-tracker",
    title="Wearable Gait Tracker",
    eyebrow="Senior design · Bioengineering capstone",
    lede="A hip-worn sensor that helps older adults understand their own fall risk at home, without waiting for a clinic visit.",
    card="Hip-worn IMU gait monitor for spotting fall risk before the first fall. First prize, Bioengineering Capstone Expo.",
    tags=["ESP32", "IMU", "Ethnography", "Usability"],
    award="First prize",
    thumb="gait-kit.jpg",
    hero="gait-kit.jpg",
    hero_alt="Gait tracker enclosure, open electronics housing, belt clip, and elastic waist strap laid out on a table",
    meta=[("Role", "Hardware lead"), ("Timeline", "2026 – 2027"), ("Team", "Bioengineering capstone team"),
          ("Tools", "ESP32, LSM6DS IMU, Arduino, KiCad, foam core")],
    sections=[
        ("problem", "The problem", """
<p>Falls are one of the leading causes of injury in older adults, yet fall risk often goes unnoticed until a fall actually happens. Assessments usually happen in a clinic or physical therapy session, which only captures how someone moves on that one day.</p>
<p>Our team set out to understand where fall-risk care falls short, and to design a wearable that helps people learn about their own fall risk at home, without needing an appointment.</p>
<div class="callout"><p><strong>Outcome:</strong> We took first prize in the bioengineering group at the Capstone Expo.</p></div>
""" + fig("gait-expo.jpg", "Zach standing beside the team's research poster and device demo at the Capstone Expo", "Presenting the project at the Capstone Expo.")),
        ("role", "My role", """
<p>From initial prototyping to design freeze, I owned the hardware and technical design of our hip-worn gait monitor.</p>
""" + ul([
            "Selected the core electronics, pairing an ESP32 microcontroller with an LSM6DS motion sensor to capture walking data at about 100 Hz, and wrote the first bill of materials.",
            "Ran the power analysis that sized the battery for multi-day use.",
            "Led usability studies with foam-core models to refine the form factor and how the device is worn.",
            "Turned user needs into measurable hardware requirements based on wearable-device safety standards, and carried the design through to freeze.",
            "Designed the custom PCB that replaces our dev-board stack (<a href=\"pcb.html\">see the PCB project</a>).",
        ]) + figs([("gait-soldering.jpg", "Zach soldering the prototype electronics at a lab bench", "Building the first electronic prototype."),
                   ("gait-electronics.jpg", "Stacked microcontroller and sensor development boards", "Dev-board prototype used to validate sensing and logging.")], "crop")),
        ("ethnography", "Ethnography", """
<p>Before committing to a solution, we needed to understand the problem from the people who deal with it every day. I led the online portion of our clinical outreach, contacting clinicians directly and posting in physical therapy and occupational therapy communities to reach more practitioners than local contacts alone.</p>
<p>I tailored the questions to each audience. With PTs, I focused on balance and gait assessments, common causes of falls, and where existing tools fail patients. With OTs, I shifted toward home safety, daily living, and adaptive equipment, since that is where much of their fall-prevention work happens.</p>
<div class="callout"><p><strong>What we learned:</strong> patients have very little insight into their own fall risk between clinical visits. That finding moved us toward a device that gives people meaningful information about themselves outside the clinic.</p></div>
""" + fig("gait-reddit-pt.jpg", "Screenshot of an outreach post asking physical therapists about gaps in fall risk assessment", "", "white")
  + fig("gait-ethnography-poster.jpg", "The project team standing with their ethnography poster", "Our ethnography poster, which I presented to the course for feedback on design goals and feasibility.")),
        ("prototyping", "Prototyping", """
<p>Once the unmet need was defined, I led the team's first round of prototyping. I built foam-core models of several possible form factors, along with mockups of the user interface.</p>
<p>The goal was to learn fast and cheaply. Instead of investing in electronics and CAD before we knew what users wanted, the foam-core models let our clinical partners handle each option and give feedback on shape, size, wearability, and how the interface should present information.</p>
""" + figs([("gait-foamcore.jpg", "Zach cutting foam core on a cutting mat", "Cutting foam-core form-factor models."),
             ("gait-gui.jpg", "Paper mockup of the phone interface showing daily step count and walking speed", "Interface mockup tested alongside the models."),
             ("gait-on-hip.jpg", "Foam-core device worn on the hip over a shirt", "Testing wear position on the hip.")], "three crop")
  + "<p>I then translated that feedback into the bill of materials for our first electronic prototype, built around a microcontroller and an inertial measurement unit (IMU) to capture movement data.</p>"),
        ("next", "Verification and next steps", """
<p>I own the physical verification tests, including confirming that the housing's geometry and mass meet the product design specification so the device is easy and comfortable to wear.</p>
""" + ul(["Assemble and bring up the custom PCB.", "Low-power firmware (buffered IMU reads with light sleep) to extend runtime.",
          "Validate gait speed against a VICON motion-capture system.", "Design the final enclosure from the board's 3D model."])),
    ],
)

PROJECTS["robot-arm"] = dict(
    slug="robot-arm",
    title="Robot Arm and Cycloidal Gearbox",
    eyebrow="Personal project · Mechanical design · In progress",
    lede="A 3D-printed two-joint arm driven by stepper motors. Right now I'm designing its shoulder: a 15:1 cycloidal gearbox I size, print, and test myself.",
    card="In progress: a 15:1 cycloidal gearbox for the shoulder of a 3D-printed 2-joint arm, sized from the arm's load with backlash predicted before testing.",
    tags=["Mechanism design", "Cycloidal drive", "MATLAB", "3D printing"],
    thumb="arm-cycloidal-disc-thumb.jpg",
    hero="arm-cycloidal-disc.jpg",
    hero_contain=True,
    hero_alt="To-scale drawing of the cycloidal disc: a 15-lobe disc inside 16 ring pins, with six output pin holes and a central bearing",
    meta=[("Role", "Solo build"), ("Timeline", "Dec 2026 – Apr 2027, in progress"),
          ("Hardware", "NEMA 17 stepper, steel pins, stock bearings"),
          ("Tools", "SolidWorks, MATLAB, Bambu Lab P2S (PLA)")],
    sections=[
        ("goal", "The goal", """
<p class="blurb">Give a NEMA 17 stepper enough torque to hold the arm's shoulder out straight, using a gearbox I design, print, and test myself.</p>
<p>The arm is two printed links with a small servo claw. Held out horizontally, it's more than the motor can lift directly. I chose a cycloidal drive because it gets a high ratio in one compact stage. Its backlash also comes from clearances I set, so I can predict it on paper and then measure it.</p>
""" + nums([("15:1", "single-stage ratio"), ("~2×", "torque margin on the shoulder"), ("< 1°", "backlash target for v1")])),
        ("ratio", "Choosing the ratio", """
<p class="blurb">The first ratio I picked was too low once I used a realistic efficiency for printed parts.</p>
<p>I started at 10:1, which assumed the gearbox would be about 90% efficient. That's fair for a belt, but optimistic for plastic parts rolling on steel pins. At a more realistic 70%, 10:1 left almost no margin.</p>
<div class="callout"><p><strong>Design change:</strong> 10:1 → 15:1. That keeps about a 2× safety margin on the shoulder at 70% efficiency.</p></div>
"""),
        ("design", "How it works", """
<p class="blurb">An eccentric shaft wobbles a lobed disc around a ring of steel pins, and every input turn moves the disc back by one lobe.</p>
<p>The disc has 15 lobes inside 16 pins, so the output turns once for every 15 turns of the motor. Two discs run half a turn apart to cancel the wobble's vibration. Pins on the output hub pass through holes in both discs and pick up the slow rotation. Everything is printed in PLA except the steel pins and stock ball bearings.</p>
<div class="callout"><p><strong>Design change:</strong> the two disc bearings have to slide onto the shaft from opposite ends, which made the motor-side collar too thin for a set screw. The printed v1 shaft grips the motor's D-shaped shaft by shape alone; the machined v2 shaft gets the set screw back.</p></div>
"""),
        ("checks", "Checking the loads", """
<p class="blurb">Hand calculations at the motor's stall torque passed everywhere except one place: the plastic around the output pins.</p>
<p>I checked the pins, the disc contact, and the bearings at worst-case load before printing anything. The pins and bearings had plenty of margin. The PLA output plate didn't: the pins would crush the plastic they sit in.</p>
<div class="callout"><p><strong>Design change:</strong> I added a tie ring joining the free ends of the output pins so they share the load. Until that's proven, v1 is only turned by hand, and v2 moves to an aluminum output plate.</p></div>
"""),
        ("fits", "Print fits and backlash", """
<p class="blurb">I printed test holes before designing any fits, because a 3D printer doesn't make holes the size you draw.</p>
<p>A test coupon with holes in small steps showed they print about 0.2 mm undersize, so the pin holes are drawn oversize to match. I also printed and tested the motor-shaft bore on the real motor. From the chosen clearances, the backlash budget predicts about 0.9° for v1 and half that for v2.</p>
<div class="callout"><p><strong>Design change:</strong> every pressed-pin and bearing hole is now sized from the coupon results instead of the nominal dimension.</p></div>
"""),
        ("next", "Status", """
<p class="blurb">Calculations and fit tests are done. v1 gets printed and assembled in January 2027.</p>
""" + ul(["<strong>v1:</strong> confirm it turns a full output revolution smoothly at exactly 15:1.",
          "<strong>v2:</strong> tighter clearances, an aluminum output plate, and a machined shaft, with the backlash prediction written down before testing.",
          "<strong>Testing:</strong> backlash, stiffness, efficiency, and repeatability, published here as predicted vs. measured.",
          "<strong>Then:</strong> mount the gearbox on the arm's shoulder."])),
    ],
)

PROJECTS["pcb"] = dict(
    slug="pcb",
    title="Custom PCB for the Gait Tracker",
    eyebrow="Senior design · Electronics",
    lede="A 35 × 35 mm, 2-layer board that combines a microcontroller, motion sensor, battery charging, a real-time clock, and microSD logging, replacing a stack of three development boards.",
    card="35 × 35 mm, 2-layer KiCad board with LiPo charging, reverse-polarity protection, and an RF keep-out. 57 parts, machine-assembled.",
    tags=["KiCad", "Power design", "DFM", "JLCPCB"],
    thumb="pcb-render.jpg",
    hero="pcb-render.jpg",
    hero_contain=True,
    hero_alt="3D render of the custom gait tracker circuit board with ESP32 module, microSD slot, and battery connector",
    meta=[("Role", "Sole designer"), ("Board", "2 layers, 35 × 35 mm"), ("Parts", "57 components, 80 vias"),
          ("Tools", "KiCad, JLCPCB assembly")],
    sections=[
        ("overview", "Overview", """
<p>I owned this board from start to finish, taking it from schematic through layout to manufacturing files. It builds on our dev-board prototype to make the device smaller, more efficient, and easier to wear.</p>
""" + nums([("35 × 35 mm", "board outline"), ("2", "copper layers"), ("57", "components"), ("80", "vias"), ("0402 / 0603", "passive sizes")])),
        ("requirements", "Requirements", "<p>Four product requirements set the board's electrical and physical constraints.</p>" + table(
            ["Requirement", "What it meant for the PCB"],
            [["Runs at least 16 hours on a charge", "Power budget sets battery size (650–850 mAh on current firmware); low-sleep-current MCU; wide power traces to avoid brownouts"],
             ["Syncs to the interface within 60 seconds", "Bluetooth LE module with its antenna at a board corner and a copper keep-out"],
             ["Accurate gait data, timestamped over days", "IMU near the board center; 104 Hz raw logging to microSD; battery-backed RTC"],
             ["Small and safe to wear", "35 × 35 mm, 0402 passives, reverse-polarity protection, controlled charge current"]])),
        ("power", "Power architecture", """
<p>Plugged in, USB powers the board through a Schottky diode while the charger fills the battery. Unplugged, a load-sharing FET switches the battery in. Either way, one regulator feeds every chip, and a polarity FET blocks a reversed battery.</p>
""" + fig("pcb-power.jpg", "Block diagram: USB-C and LiPo battery feed a 3.3 V regulator through a Schottky diode and load-sharing FET, powering the ESP32, IMU, RTC, and microSD", "One protected 3.3 V rail, fed from USB or the battery.", "white pad")),
        ("layout", "Layout and decisions", fig("pcb-layout.jpg", "KiCad layout view of the two-layer board with the antenna area marked in the top corner", "Antenna area in the corner with a copper keep-out; IMU near the center.", "white narrow") + table(
            ["Decision", "Why"],
            [["ESP32-C3-MINI-1 module instead of the Feather's ESP32", "Lowest sleep current, built-in USB (no USB-serial chip), Bluetooth 5"],
             ["Load-sharing power path (Schottky diode + P-MOSFET)", "The board runs from USB when plugged in, so the charger only charges the battery"],
             ["Reverse-polarity MOSFET on the battery input", "Blocks a reversed battery, the failure we saw in prototyping"],
             ["Latching button switching the regulator's enable pin", "Tiny switch, and charging still works when the device is off"],
             ["RTC backed up by the main battery", "Keeps time while off without a coin cell, saving board space"],
             ["Antenna at a board corner with a copper keep-out", "Preserves Bluetooth range for the 60-second sync requirement"],
             ["IMU near the board center", "Least board flex and farthest from warm power parts"]])),
        ("failure", "A failure that shaped the design", """
<p>During prototyping, a battery overheated. I traced the failure and designed it out of this revision: a reverse-polarity MOSFET now blocks a reversed battery, and the charger's current is limited. Finding that failure on cheap dev boards, before committing to a custom board, was exactly the point of prototyping first.</p>
"""),
        ("lessons", "Lessons learned", ul([
            "<strong>Power budget drives physical size.</strong> Battery capacity, not the electronics, set the device's footprint.",
            "<strong>Placement decides RF performance.</strong> The antenna, battery, and connectors had to be arranged before anything else.",
            "<strong>Prototype with dev boards first.</strong> It exposed real failure modes cheaply.",
        ]) + "<h3>Skills</h3>" + skills(["Schematic capture", "PCB layout (KiCad)", "Battery and power-path design", "Sensor integration (IMU, I2C, SPI)",
                                          "Embedded firmware (Arduino, ESP32)", "DFM for machine assembly", "Failure investigation"])),
    ],
)

PROJECTS["keychain"] = dict(
    slug="keychain",
    title="Pocket OLED Handheld",
    eyebrow="Personal project · Embedded",
    lede="A battery-powered ESP32-C3 handheld with a 128 × 64 OLED, a two-button interface, three games, and deep-sleep power management. Designed, wired, programmed, and enclosed as an anniversary gift.",
    card="Battery-powered ESP32-C3 handheld with games, a two-button UI, and deep-sleep power management, built as a gift.",
    tags=["ESP32-C3", "C++", "Low power", "3D printing"],
    thumb="keychain-final.jpg",
    hero="keychain-final.jpg",
    hero_alt="Finished white 3D-printed handheld with a small OLED screen and two buttons",
    meta=[("Role", "Solo build"), ("Timeline", "Fall 2026"), ("Hardware", "XIAO ESP32-C3, SSD1306 OLED, 1100 mAh LiPo"),
          ("Tools", "Arduino IDE, C++, perfboard, 3D printing")],
    sections=[
        ("goal", "The goal", """
<p>Build a giftable handheld that works with only two buttons, runs for weeks on one charge, and charges over USB-C. Constraints: off-the-shelf parts, a small footprint, and a hard deadline.</p>
"""),
        ("system", "System design", """
<p>Every pin was chosen for a reason, mostly to keep deep-sleep wake reliable and the battery reading accurate.</p>
""" + table(["Function", "Pin", "Why this pin"],
            [["OLED (I2C)", "D4 / D5", "Default I2C pins, no boot-time role"],
             ["Buttons", "D2 / D3", "Among the only pins (GPIO 0–5) that can wake the chip from deep sleep"],
             ["Battery sense", "A1", "On the ADC that keeps working while Wi-Fi is on, and not a boot-mode pin"],
             ["Power", "Switch in series with the battery", "The XIAO doesn't expose an enable pin"]]) + """
<p>Battery voltage is read through a 330 kΩ / 330 kΩ divider with a 100 nF capacitor. It draws about 6 µA from the battery, and the capacitor supplies the brief current the ADC needs for each reading. External 10 kΩ pull-ups keep wake-from-sleep reliable.</p>
"""),
        ("build", "Build", figs([("keychain-parts.jpg", "Components laid out: OLED, microcontroller, perfboard, buttons, and LiPo battery", "Parts before assembly."),
                                 ("keychain-breadboard.jpg", "Breadboard prototype connected to the battery", "Breadboard prototype, used to validate the I2C bus, buttons, and battery charging and measurement."),
                                 ("keychain-perfboard.jpg", "Hand-wired perfboard with the microcontroller and wiring", "Perfboard build: USB-C at the board edge, divider and pull-ups next to their pins.")], "three crop")
         + "<p>The final stack goes OLED and buttons, perfboard, microcontroller, then foam and Kapton tape insulating the battery, all inside a 3D-printed enclosure.</p>"
         + fig("keychain-final-2.jpg", "Finished handheld showing the OLED screen and buttons", "The finished handheld.", "narrow")),
        ("firmware", "Firmware and power", """
<p>The firmware is an event-driven state machine: a boot animation, a Wi-Fi time sync on cold boot, a main menu, three games, and messages. High scores and the last known time persist in flash.</p>
""" + ul(["CPU runs at 80 MHz to save power.", "After 45 s idle it shows a screensaver, then enters deep sleep 30 s later; either button wakes it.",
          "I verified the firmware by compiling against the real display library on my computer and running scripted button-press simulations before flashing hardware."])
  + nums([("~35 mA", "estimated active current"), ("~0.1 mA", "estimated deep-sleep current"), ("~6 weeks", "estimated typical use per charge")])
  + "<p class=\"muted\">Power figures are design estimates; measured values are next.</p>"),
        ("tradeoffs", "Trade-offs", ul([
            "The slide switch disconnects the battery, so it only charges over USB when the switch is on.",
            "There's no RTC crystal, so time drifts in deep sleep; it resyncs on cold boot when known Wi-Fi is nearby.",
            "Battery percentage reads near 100% while plugged in, because the reading sees the charger voltage.",
        ]) + "<p><strong>Next:</strong> a custom KiCad carrier board to replace the perfboard.</p>"),
    ],
)

PROJECTS["jam-on"] = dict(
    slug="jam-on",
    title="Jam On!",
    eyebrow="Art of Making · Accessible design",
    lede="Modular, tactile music tools that help visually impaired children take part in music education.",
    card="Tactile, modular music tools for visually impaired children. First place, Art of Making, Swanson Design Expo.",
    tags=["Arduino", "Laser cutting", "3D printing", "User testing"],
    award="First place",
    thumb="jamon-kids.jpg",
    hero="jamon-kids.jpg",
    hero_alt="Children pressing tactile buttons on the laser-cut Jam On! music board",
    meta=[("Role", "Prototyping, fabrication, media"), ("Course", "Art of Making, Pitt"), ("Team", "7 students"),
          ("Tools", "Arduino, laser cutter, 3D printing")],
    sections=[
        ("overview", "Overview", """
<p>We started with an issue rather than a product: music education can leave visually impaired students behind. Our goal was to close that gap with tools children could explore by touch.</p>
<div class="callout"><p><strong>Outcome:</strong> First place in the "Art of Making" category at the Swanson School of Engineering Design Expo.</p></div>
""" + video("6jnFwDuxPgM", "Jam On! project video")),
        ("role", "My contributions", ul([
            "Worked heavily on rapid prototyping and manufacturing of our early prototypes.",
            "Helped with the electronics and code.",
            "Produced most of the project's media, including the photography and the video above.",
        ])),
        ("process", "Process", """
<h3>Design thinking</h3>
<p>We framed the problem with "How might we" ideation and chose the direction we thought best addressed it.</p>
""" + fig("jamon-hmw.jpg", "Sticky notes from a How Might We ideation session", "") + """
<h3>Simulating function</h3>
<p>We quickly built low-fidelity prototypes from cardboard and foam core to simulate the experience of a working device, then used what we learned to decide what the final product needed.</p>
""" + fig("jamon-pretotype.jpg", "Cardboard prototype with white tactile buttons", "Cardboard and foam-core prototype.")),
        ("final", "Final product", """
<p>We built the final product with laser cutting and 3D printing. To make it modular and easy to customize, tiles attach with nickel-coated magnets. An Arduino reads which button is pressed by monitoring whether its pins are high or low, and plays the matching tone.</p>
""" + figs([("jamon-final.jpg", "Hand lifting a magnetic tile out of the laser-cut board, showing wiring underneath", "Magnetic, swappable tiles."),
             ("jamon-parts.jpg", "Laser-cut wooden tiles and black acrylic frame before assembly", "Laser-cut parts before assembly.")], "crop-wide")),
    ],
)

PROJECTS["medical-product-design"] = dict(
    slug="medical-product-design",
    title="Medical Product Design",
    eyebrow="BIOENG 1024 · Individual project",
    lede="Taking a home blood pressure monitor from sketches to a finished, painted looks-like model and vacuum-formed packaging.",
    card="Sketching, foam-core modeling, 3D printing, vacuum forming, and finishing a looks-like medical device and its packaging.",
    tags=["SolidWorks", "Fusion 360", "Vacuum forming", "Finishing"],
    thumb="bioeng-final.jpg",
    hero="bioeng-final.jpg",
    hero_alt="Finished painted looks-like model of a home blood pressure monitor with display and buttons",
    meta=[("Role", "Individual project"), ("Course", "BIOENG 1024, Pitt"), ("Focus", "Industrial design process"),
          ("Tools", "SolidWorks, Fusion 360, 3D printing, vacuum forming")],
    sections=[
        ("sketching", "Sketching", """
<p>The course started with sketching: exercises and orthographic projections of primitives to learn the technique, then exploded and isometric views of more complex products.</p>
""" + fig("bioeng-sketch.jpg", "Pencil sketch of the blood pressure monitor concept with cuff and tubing", "", "white")),
        ("prototyping", "Ideation and prototyping", """
<p>After sketching came foam-core modeling, a quick "looks-like" model used to test the need for the product by simulating function before investing in detailed CAD.</p>
""" + fig("bioeng-model.jpg", "Foam-core model of the monitor with a hand-drawn display and buttons", "Foam-core looks-like model.", "narrow") + """
<p>I then explored quick prototyping processes with 3D printing and vacuum forming, modeling parts in both SolidWorks and Fusion 360.</p>
""" + figs([("bioeng-vacuum.jpg", "Clear vacuum-formed shell next to the 3D-printed mold used to form it", "A vacuum-formed part next to its printed mold."),
             ("bioeng-prototypes.jpg", "3D-printed prototype parts on a blue background", "3D-printed prototype parts.")], "crop-wide")),
        ("finishing", "Refining the model", """
<p>To make the printed parts presentable, I sanded from 80 to 220 grit, masked imperfections with filler putty, and painted in multiple rounds for the final sheen. The faceplate was made with vinyl cutting and back-painting. Feel and look both matter when testing a product with people, so this step isn't cosmetic.</p>
""" + figs([("bioeng-shell.jpg", "Primed 3D-printed enclosure shell before final paint", "Shell after sanding and priming."),
             ("bioeng-packaged.jpg", "Finished monitor in clear vacuum-formed blister packaging", "Final model in vacuum-formed packaging.")], "crop-wide")),
    ],
)

PROJECTS["bridge"] = dict(
    slug="bridge",
    title="Truss Bridge Analysis",
    eyebrow="ENGR 0135 · Statics",
    lede="Solving and optimizing a truss bridge by hand and in MATLAB, then modeling it in SolidWorks to compare simulated member forces against the hand calculations.",
    card="Truss optimized in MATLAB, modeled with SolidWorks weldments, and checked against hand-calculated member forces.",
    tags=["MATLAB", "SolidWorks", "FEA", "Statics"],
    thumb="bridge-model.jpg",
    hero="bridge-model.jpg",
    hero_contain=True,
    hero_alt="SolidWorks render of the wooden truss bridge model",
    meta=[("Role", "Lead engineer"), ("Course", "ENGR 0135, Pitt"), ("Team", "Course project group"),
          ("Tools", "MATLAB, SolidWorks weldments and simulation")],
    sections=[
        ("approach", "Approach", """
<p>As lead engineer for my group, I solved and optimized the bridge in MATLAB, then took the optimized geometry into SolidWorks.</p>
<p>I used subassemblies to keep the model manageable, and weldments to analyze the bridge in a more realistic setting than hand-solving each member force.</p>
"""),
        ("results", "Analyzing the results", """
<p>With the weldment model, my group compared the member forces reported by the simulation against our hand calculations, and worked out where and why they differed.</p>
""" + fig("bridge-fea.jpg", "SolidWorks simulation of the truss with members colored by axial force", "Simulated member forces, colored by magnitude.", "white")),
    ],
)

PROJECTS["vital-wear"] = dict(
    slug="vital-wear",
    title="Vital Wear",
    eyebrow="Art of Making · Wearables",
    lede="A shirt that combines user experience with health monitoring, using a sewable microcontroller, a heart rate sensor, and LEDs stitched in with conductive thread.",
    card="Wearable prototype with a sewable microcontroller, heart rate sensor, and LEDs wired with conductive thread.",
    tags=["Bluefruit", "Wearables", "E-textiles"],
    thumb="vital-shirt.jpg",
    hero="vital-shirt.jpg",
    hero_alt="Close-up of the shirt with a circular microcontroller and LEDs connected by stitched conductive thread",
    meta=[("Role", "Electronics and ideation"), ("Course", "Art of Making, Pitt"), ("Team", "Course project group"),
          ("Tools", "Adafruit Bluefruit, conductive thread")],
    sections=[
        ("overview", "Overview", """
<p>We identified a gap in wearable technology that combines user experience with health monitoring, and built a working shirt to explore it.</p>
""" + video("EEXkb-0VPnA", "Vital Wear project video")),
        ("role", "My contributions", ul([
            "Assembled the electronics and coded the outputs.",
            "Planned how the conductive thread was laid out to connect the LEDs as efficiently as possible.",
            "Helped ideate and develop the concept.",
        ])),
        ("build", "Build", """
<p>We used a Bluefruit microcontroller for its built-in features that help with wearables. Before construction, we laid out every input and output so we knew how they would work together. Conductive thread connects the LEDs and completes the circuit from the battery to the microcontroller.</p>
""" + figs([("vital-layout.jpg", "Hand-drawn wiring diagram of inputs and outputs around the Bluefruit board", "Input and output layout."),
             ("vital-flat.jpg", "Shirt laid flat with LEDs and thread traces visible", "Finished shirt.")], "crop-wide")),
    ],
)

for k in PROJECT_ORDER:
    PROJECTS[k]["slug"] = k

# --------------------------------------------------------------------------------------------
def card(slug, featured=False):
    p = PROJECTS[slug]
    tags = "".join(f"<li>{t}</li>" for t in p["tags"])
    badge = f'<span class="badge">{p["award"]}</span>' if p.get("award") else ""
    cls = "card featured" if featured else "card"
    return f'''<a class="{cls}" href="{slug}.html">
  <div class="card-img"><img src="img/{p["thumb"]}" alt="" loading="lazy"></div>
  <div class="card-body">{badge}<h3>{p["title"]}</h3><p>{p["card"]}</p><ul class="tags">{tags}</ul><span class="card-more">View project →</span></div>
</a>'''

INDEX = f'''<div class="wrap">
  <section class="hero">
    <div>
      <p class="eyebrow">Mechanical + Bioengineering · Pitt, April 2027</p>
      <h1>I design, build, and test hardware.</h1>
      <p class="lede">A year of medical device R&amp;D at J&amp;J MedTech, a patented test fixture, and a habit of building things to find out what's wrong with them.</p>
      <div class="btns">
        <a class="btn primary" href="#work">View my work</a>
        <a class="btn" href="resume.pdf" target="_blank" rel="noopener">Resume</a>
        <a class="btn" href="mailto:zachbaker003@gmail.com">Get in touch</a>
      </div>
    </div>
    <figure class="hero-photo"><img src="img/gait-soldering.jpg" alt="Zach soldering prototype electronics at a lab bench" style="object-position:50% 80%"></figure>
  </section>

  <div class="stats">
    <div class="stat"><b>1 yr</b><span>R&amp;D co-op, J&amp;J MedTech</span></div>
    <div class="stat"><b>1</b><span>patent, test fixture</span></div>
    <div class="stat"><b>2</b><span>first-place design awards</span></div>
    <div class="stat"><b>3.9</b><span>GPA, Frederick Honors College</span></div>
  </div>

  <section id="work">
    <div class="section-head"><h2>Selected work</h2><span class="muted mono" style="font-size:13px">{len(PROJECT_ORDER)} projects · <a href="skills.html">skills map →</a></span></div>
    {card("gait-tracker", featured=True)}
    <div class="grid">
      {"".join(card(s) for s in PROJECT_ORDER[1:])}
    </div>
  </section>

  <section class="cta">
    <div><h2>Graduating April 2027.</h2><p>Looking for full-time roles in hardware, mechatronics, and medical device development.</p></div>
    <a class="btn" href="mailto:zachbaker003@gmail.com">zachbaker003@gmail.com</a>
  </section>
</div>'''

ABOUT = '''<div class="wrap">
  <section class="about">
    <figure class="about-photo"><img src="img/headshot.jpg" alt="Portrait of Zach Baker"></figure>
    <div class="content">
      <p class="eyebrow">About</p>
      <h1 style="margin-bottom:24px">Zach Baker</h1>
      <p>I'm an honors undergraduate at the University of Pittsburgh's Swanson School of Engineering, completing a dual degree in Mechanical Engineering and Bioengineering in April 2027.</p>
      <p>I like design that starts with the people who will use it. On <a href="jam-on.html">Jam On!</a>, that meant building music tools for visually impaired children, which won first place in "Art of Making" at the Swanson Design Expo. On my <a href="gait-tracker.html">senior design project</a>, it meant talking to physical and occupational therapists before designing anything, and later leading the hardware for a gait tracker that took first prize at the Capstone Expo.</p>
      <p>I spent 2025 as a product development co-op at Johnson &amp; Johnson MedTech's Heart Recovery division, designing test methods and fixtures for cardiac assist devices. One of those fixtures is now patented.</p>
      <p>I do my best work with people who approach problems differently than I do, and I'm looking for a full-time hardware role where I can keep designing, building, and testing.</p>
      <div class="btns">
        <a class="btn primary" href="resume.pdf" target="_blank" rel="noopener">Download resume</a>
        <a class="btn" href="mailto:zachbaker003@gmail.com">Email me</a>
        <a class="btn" href="https://www.linkedin.com/in/bakerzachj/" target="_blank" rel="noopener">LinkedIn</a>
      </div>

      <h2 style="margin:56px 0 12px">Experience</h2>
      <ul class="timeline">
        <li><span>2026 – 2027</span><div><strong>Hardware Lead, Bioengineering Capstone</strong><br>Wearable gait tracker; first prize, Capstone Expo</div></li>
        <li><span>Jan – Dec 2025</span><div><strong>Product Development Co-op, J&amp;J MedTech – Heart Recovery</strong><br>Test methods, fixture design, CAPA investigation; patented test fixture</div></li>
        <li><span>2024 – present</span><div><strong>Undergraduate Research Assistant, Schneider Lab</strong><br>Micro-CT imaging, image segmentation in Python and MATLAB</div></li>
        <li><span>Leadership</span><div><strong>Secretary, Engineers Without Borders (Pitt)</strong> · <strong>Secretary &amp; Social Chair, SEMS</strong></div></li>
      </ul>

      <h2 style="margin:40px 0 16px">Tools</h2>
      <ul class="skills">
        <li>SolidWorks (CSWA)</li><li>Fusion 360</li><li>GD&amp;T</li><li>FEA</li><li>KiCad</li><li>ESP32 / Arduino</li>
        <li>C / C++</li><li>Python</li><li>MATLAB</li><li>Minitab</li><li>3D printing</li><li>Laser cutting</li>
        <li>Test method development</li><li>FMEA</li><li>Design controls</li>
      </ul>
    </div>
  </section>
</div>'''

NOT_FOUND = '''<div class="wrap" style="padding:96px 0">
  <p class="eyebrow">404</p>
  <h1>That page doesn't exist.</h1>
  <p class="lede">It may have moved. Try the <a href="index.html">project list</a> instead.</p>
</div>'''

# ---------- Skills map (skills.html) ----------
# Three rings: field -> skill -> project. Only link a skill to a project whose page
# (or the About page, for co-op and lab work) actually shows it.
SKILLMAP_FIELDS = [
    {"id": "me",  "k": "MECHE",    "short": "MechE",    "name": "Mechanical Engineering"},
    {"id": "bio", "k": "BIOE",     "short": "BioE",     "name": "Bioengineering"},
    {"id": "rob", "k": "ROBOTICS", "short": "Robotics", "name": "Robotics & Mechatronics"},
]
# Order matters: neighbors around the ring share fields, so wires stay short.
SKILLMAP_SKILLS = [
    {"id": "cad",   "short": "CAD",                "name": "CAD modeling",                "note": "SolidWorks (CSWA), Fusion 360",              "f": ["me"],        "p": ["bridge", "medical-product-design", "robot-arm"]},
    {"id": "fea",   "short": "FEA & statics",      "name": "FEA and statics",             "note": "SolidWorks Simulation vs. hand calcs",       "f": ["me"],        "p": ["bridge"]},
    {"id": "num",   "short": "Numerical analysis", "name": "Numerical analysis",          "note": "MATLAB optimization, Python",                "f": ["me", "bio"], "p": ["bridge", "schneider", "robot-arm"]},
    {"id": "test",  "short": "Test methods",       "name": "Test methods and fixtures",   "note": "Fixture design, CAPA investigation",         "f": ["me", "bio"], "p": ["jnj"]},
    {"id": "med",   "short": "Medical devices",    "name": "Medical device design",       "note": "Design controls, looks-like models",         "f": ["bio", "me"], "p": ["jnj", "medical-product-design", "gait-tracker"]},
    {"id": "img",   "short": "Imaging",            "name": "Imaging and segmentation",    "note": "Micro-CT, Python, MATLAB",                   "f": ["bio"],       "p": ["schneider"]},
    {"id": "user",  "short": "User research",      "name": "User research and usability", "note": "PT/OT interviews, user testing",             "f": ["bio"],       "p": ["jam-on", "gait-tracker"]},
    {"id": "wear",  "short": "Wearables",          "name": "Wearable sensing",            "note": "IMU, heart rate, e-textiles",                "f": ["bio", "rob"], "p": ["gait-tracker", "vital-wear"]},
    {"id": "sense", "short": "Sensors & logging",  "name": "Sensors and data logging",    "note": "IMU over I2C/SPI, microSD",                  "f": ["rob", "bio"], "p": ["gait-tracker", "pcb"]},
    {"id": "fw",    "short": "Firmware",           "name": "Embedded firmware",           "note": "ESP32, Arduino, C/C++",                      "f": ["rob"],       "p": ["jam-on", "gait-tracker", "vital-wear", "pcb", "keychain"]},
    {"id": "pcbd",  "short": "PCB design",         "name": "PCB design",                  "note": "KiCad schematic and layout",                 "f": ["rob"],       "p": ["pcb"]},
    {"id": "power", "short": "Power design",       "name": "Power and battery design",    "note": "LiPo charging, deep sleep",                  "f": ["rob"],       "p": ["pcb", "keychain"]},
    {"id": "proto", "short": "Prototyping",        "name": "Rapid prototyping",           "note": "3D printing, laser cutting, vacuum forming", "f": ["me", "rob"], "p": ["medical-product-design", "jam-on", "gait-tracker", "keychain", "robot-arm"]},
    {"id": "mech",  "short": "Mechanisms",         "name": "Mechanism design",            "note": "Cycloidal gearing, bearing and pin load checks", "f": ["me", "rob"], "p": ["robot-arm"]},
    {"id": "dfm",   "short": "DFM & GD&T",         "name": "DFM and GD&T",                "note": "Drawings, machine-assembly design",          "f": ["me", "rob"], "p": ["jnj", "pcb"]},
]
# Outer ring. Project pages pull title and thumbnail from PROJECTS; co-op and lab link to About.
SKILLMAP_PROJECT_INFO = {
    "bridge":       ("Truss Bridge",  "MATLAB · SolidWorks"),
    "medical-product-design": ("Med. Product", "Looks-like model"),
    "jam-on":       ("Jam On!",       "First place · Swanson Expo"),
    "gait-tracker": ("Gait Tracker",  "Capstone · first prize"),
    "vital-wear":   ("Vital Wear",    "E-textiles"),
    "pcb":          ("Custom PCB",    "KiCad · 2-layer"),
    "keychain":     ("OLED Handheld", "ESP32-C3 · gift build"),
    "robot-arm":    ("Robot Arm",     "In progress · 15:1 gearbox"),
}
SKILLMAP_PROJECTS = [
    {"id": "jnj",       "short": "J&J co-op",     "name": "J&J MedTech co-op", "sub": "Co-op · 2025",     "glyph": "J&J", "href": "about.html"},
    {"id": "schneider", "short": "Schneider Lab", "name": "Schneider Lab",     "sub": "Research · 2024–", "glyph": "LAB", "href": "about.html"},
] + [
    {"id": k, "short": short, "name": PROJECTS[k]["title"].replace("Custom PCB for the Gait Tracker", "Custom PCB"),
     "sub": sub, "img": "img/" + PROJECTS[k]["thumb"], "href": k + ".html"}
    for k, (short, sub) in SKILLMAP_PROJECT_INFO.items()
]

import json as _json
_SKILLMAP_JSON = _json.dumps({"fields": SKILLMAP_FIELDS, "skills": SKILLMAP_SKILLS, "projects": SKILLMAP_PROJECTS},
                             ensure_ascii=False).replace("</", "<\\/")

# Full technical skills list, shown under the tiles on skills.html.
# Each entry: (skill, [where it shows], "core skill ids"). Where = project slugs, or "jnj" / "schneider" (About page).
# Core skill ids are SKILLMAP_SKILLS ids; picking that skill or its field on the page filters this list.
# Only list what a project page, the About page, or the resume shows. Planned work goes in once it's done.
SKILL_INVENTORY = [
    ("Mechanical design and CAD", [
        ("SolidWorks parts and assemblies (CSWA)", ["jnj", "bridge", "medical-product-design"], "cad"),
        ("Engineering drawings with GD&T", ["jnj"], "dfm cad"),
        ("SolidWorks weldments", ["bridge"], "cad"),
        ("Fusion 360", ["medical-product-design"], "cad"),
        ("Onshape", [], "cad"),
        ("Test fixture design", ["jnj"], "test cad"),
        ("Drawings and BOMs for machine shops", ["jnj"], "dfm"),
        ("Cycloidal gear design", ["robot-arm"], "mech"),
        ("Bearing selection and L10 life", ["robot-arm"], "mech"),
        ("Electronics enclosure design", ["keychain"], "proto cad"),
    ]),
    ("Analysis", [
        ("Statics and stress hand calculations", ["bridge", "robot-arm"], "fea"),
        ("FEA in SolidWorks Simulation", ["bridge"], "fea"),
        ("Contact stress, pin shear, and bending checks", ["robot-arm"], "mech fea"),
        ("Truss optimization in MATLAB", ["bridge"], "num fea"),
        ("Torque and gear-ratio sizing", ["robot-arm"], "mech"),
        ("Backlash budgeting from clearances", ["robot-arm"], "mech dfm"),
        ("Design of experiments", ["schneider"], "num"),
        ("Statistical analysis in Minitab", ["jnj"], "num test"),
    ]),
    ("Prototyping and fabrication", [
        ("FDM 3D printing (PLA)", ["robot-arm", "keychain"], "proto"),
        ("SLA 3D printing (Formlabs)", ["jnj"], "proto"),
        ("Fit coupons to calibrate printed clearances", ["robot-arm"], "proto dfm"),
        ("Laser cutting", ["jam-on"], "proto"),
        ("Vacuum forming", ["medical-product-design"], "proto med"),
        ("Foam-core models", ["gait-tracker", "medical-product-design"], "proto user"),
        ("Hand finishing and painting", ["medical-product-design"], "proto"),
        ("Soldering and perfboard wiring", ["keychain", "gait-tracker"], "proto pcbd"),
    ]),
    ("Electronics and embedded", [
        ("KiCad schematic capture", ["pcb"], "pcbd"),
        ("2-layer PCB layout with ERC/DRC", ["pcb"], "pcbd"),
        ("Ordering assembled boards (JLCPCB)", ["pcb"], "pcbd dfm"),
        ("LiPo charging and USB-C power path", ["pcb"], "power"),
        ("Reverse-polarity protection", ["pcb"], "power"),
        ("RF antenna keep-out", ["pcb"], "pcbd"),
        ("ESP32 and ESP32-C3", ["gait-tracker", "pcb", "keychain"], "fw"),
        ("Arduino", ["jam-on"], "fw"),
        ("C/C++ firmware", ["keychain", "gait-tracker"], "fw"),
        ("I2C and SPI sensors", ["gait-tracker", "keychain"], "sense fw"),
        ("IMU integration", ["gait-tracker"], "sense wear"),
        ("microSD data logging", ["gait-tracker"], "sense"),
        ("Battery sensing with an ADC divider", ["keychain"], "power"),
        ("Deep-sleep power management", ["keychain"], "power fw"),
        ("E-textiles and wearable sensors", ["vital-wear"], "wear"),
        ("NEMA 17 stepper motors", ["robot-arm"], "mech"),
    ]),
    ("Test, quality, and regulatory", [
        ("Test method development and validation", ["jnj"], "test"),
        ("Instron mechanical testing", ["jnj"], "test"),
        ("CAPA investigation", ["jnj"], "test med"),
        ("Root-cause analysis", ["jnj", "gait-tracker"], "test"),
        ("Design FMEA", ["gait-tracker"], "med"),
        ("Hazard analysis", ["gait-tracker"], "med"),
        ("Design controls", ["jnj"], "med"),
        ("Working in an ISO 13485 quality system", ["jnj"], "med"),
        ("Test reports and technical writing", ["jnj"], "test"),
        ("Patented test fixture (named inventor)", ["jnj"], "test"),
    ]),
    ("Bioengineering and lab", [
        ("Wet-lab specimen preparation", ["schneider", "jnj"], "img test"),
        ("Contrast staining", ["schneider"], "img"),
        ("Micro-CT imaging", ["schneider"], "img"),
        ("Image segmentation in Python and MATLAB", ["schneider"], "img num"),
        ("Machine-learning methods across imaging modalities", ["schneider"], "img num"),
        ("User research and clinician interviews", ["gait-tracker"], "user"),
        ("Usability testing", ["jam-on", "gait-tracker"], "user"),
        ("Accessible design", ["jam-on"], "user"),
        ("Looks-like medical device prototypes", ["medical-product-design"], "med proto"),
    ]),
    ("Software and tools", [
        ("MATLAB", ["bridge", "robot-arm", "schneider"], "num"),
        ("Python", ["schneider"], "num img"),
        ("Minitab", ["jnj"], "num test"),
        ("Arduino IDE", ["keychain", "jam-on"], "fw"),
    ]),
]

def _inventory_html():
    names = {p["id"]: (p["short"], p["href"]) for p in SKILLMAP_PROJECTS}
    core = {k["id"] for k in SKILLMAP_SKILLS}
    out = []
    for cat, items in SKILL_INVENTORY:
        lis = []
        for skill, where, keys in items:
            assert set(keys.split()) <= core, (skill, keys)
            links = " · ".join(f'<a href="{names[w][1]}">{names[w][0]}</a>' for w in where)
            lis.append(f'<li data-k="{keys}" data-p="{" ".join(where)}"><span>{skill.replace("&", "&amp;")}</span>'
                       + (f"<small>{links}</small>" if links else "") + "</li>")
        out.append(f'<section class="sm-cat"><h3>{cat}</h3><ul>{"".join(lis)}</ul></section>')
    n = sum(len(i) for _, i in SKILL_INVENTORY)
    return (f'<section class="sm-inventory" id="all-skills"><h2><span>04</span> All technical skills <em id="sm-inv-count">{n}</em></h2>'
            f'<p class="sm-inv-note" id="sm-inv-note" hidden></p>'
            f'<div class="sm-cats">{"".join(out)}</div></section>')

_SKILL_INVENTORY_HTML = _inventory_html()

SKILLS_PAGE = f'''<div class="wrap">
  <div class="sm-head">
    <div>
      <p class="eyebrow">Skills</p>
      <h1>From field, to skill, to the work behind it</h1>
      <p class="lede">Pick a field, a skill, or a project. Everything below narrows to match, down to the full list of technical skills.</p>
    </div>
    <div class="sm-status"><span id="sm-readout" aria-live="polite"></span><button class="sm-reset" id="sm-reset" type="button">Clear</button></div>
  </div>
  <div id="sm-map" class="sm-list">
    <section class="sm-fields"><h2><span>01</span> Field</h2><div class="sm-nodes" id="sm-cf"></div></section>
    <section class="sm-skills"><h2><span>02</span> Skill</h2><div class="sm-nodes" id="sm-cs"></div></section>
    <section class="sm-projects"><h2><span>03</span> Project</h2><div class="sm-nodes" id="sm-cp"></div></section>
  </div>
  <noscript><p>The filters need JavaScript; the full list below works without it.</p></noscript>
  {_SKILL_INVENTORY_HTML}
</div>
<script type="application/json" id="sm-data">{_SKILLMAP_JSON}</script>
<script src="js/skills-map.js" defer></script>'''

PAGES = {
    "index.html": ("Zach Baker · Mechanical & Bioengineering",
                   "Portfolio of Zach Baker: hardware design, prototyping, and test. Mechanical and bioengineering, University of Pittsburgh.",
                   "work", INDEX),
    "skills.html": ("Skills map · Zach Baker",
                    "How Zach Baker's mechanical, bioengineering, and mechatronics skills connect to his projects.",
                    "skills", SKILLS_PAGE),
    "about.html": ("About · Zach Baker", "About Zach Baker, mechanical and bioengineering student at the University of Pittsburgh.", "about", ABOUT),
    "404.html": ("Page not found · Zach Baker", "Page not found.", "", NOT_FOUND),
}
