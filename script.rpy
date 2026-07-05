# The script of the game goes in this file.

# Characters - TCHM
define mn = Character("Man")

# Characters - TR
define m = Character("You")
define mi = Character("Mila")
define do = Character ("Doctor")
define p = Character("[playername]")

# Characters - TWO
define c = Character("Camille", image="camille", window_left_padding=150)
define d = Character("Dave")
define j = Character("Jolie")
define tv = Character("TV")
define t = Character("Camille", image="camille")

# Characters - All
define u = Character("???")

# BG - TCHM
image snow street lit = "images/tchm/bg/streetsnowylightson.bmp"
image snow street off = "images/tchm/bg/streetsnowylightsoff.bmp"
image snow fall lit = "images/tchm/bg/streetsnowfalllightson.bmp"
image snow fall off = "images/tchm/bg/streetsnowfallightsoff.bmp"
image dark sky = "images/tchm/bg/darksky.bmp"
image dark sky cloudy = "images/tchm/bg/darkskycloudy.bmp"
image dark sky moon = "images/tchm/bg/darkskycloudymoon.bmp"
image credits_image = "images/tchm/bg/creditsblack.png"

# BG - TR
image bg outside = "images/tr/bg/02.jpg"
image bg outside night = "images/tr/bg/06.jpg"
image bg beach night = "images/tr/bg/beach_night_no_moon.jpg"
image bg beach night moon = "images/tr/bg/beach_night_with_moon.jpg"
image bg beach day = "images/tr/bg/beach_noon.jpg"
image bg beach sunset = "images/tr/bg/beach_sunset.jpg"
image bg hospital hall = "images/tr/bg/bg_hospital_room.png."
image bg forest path = "images/tr/bg/forest_bg_01.jpg"
image bg forest = "images/tr/bg/forest_02.jpg"
image bg forest cliff = "images/tr/bg/forest_cliff.jpg"
image bg jail = "images/tr/bg/holding_cell.jpg"
image bg hospital = "images/tr/bg/hospital.jpg"
image bg beach day 2 = "images/tr/bg/sort_of_beautiful_beach_day.jpg"
image bg beach night 2 = "images/tr/bg/sort_of_beautiful_beach_night.jpg"
image bg beach sunset 2 = "images/tr/bg/sort_of_beautiful_beach_sunset.jpg"
image bg dark jail = "images/tr/bg/dark_cell.png"
image bg white = "images/tr/bg/white.jpg"
image credits_image = "images/tr/bg/smallercredits.png"

# BG - TWO
image bg outside school = "images/two/bg/another_school_building_day.jpg"
image bg basketball court = "images/two/bg/basketball court.jpg"
image bg hospital = "images/two/bg/hospital.jpg"
image bg children park = "images/two/bg/childrens_park_day.jpg"
image bg classroom = "images/two/bg/classroom.png"
image bg school gate = "images/two/bg/generic_school_gate.jpg"
image bg hospital room = "images/two/bg/hospital.jpg"
image bg hospital night = "images/two/bg/hospitalCorridor.png"
image bg kitchen = "images/two/bg/kitchen_day.jpg"
image bg park = "images/two/bg/park_no_fence_day.jpg"
image bg school hallway = "images/two/bg/school_corridor_background.jpg"
image bg science lab = "images/two/bg/school_science_lab_day05.jpg"
image bg town day = "images/two/bg/urban_day.jpg"
image bg book store = "images/two/bg/book_shop.jpg"
image bg market = "images/two/bg/market street.png"
image bg library = "images/two/bg/library.png"
image bg roof = "images/two/bg/uncle mugen rooftop afternoon.jpg"
image bg cafe = "images/two/bg/uncle_mugen_cafe_day.jpg"
image bg cafe fire = "images/two/bg/uncle_mugen_cafe_fire.jpg"
image bg bathroom = "images/two/bg/toilet_03.jpg"
image credits_image = "images/two/bg/credits.png"

# Sprites - TCHM
# None

# Sprites - TR
image mila angry = "images/tr/sprites/angry.png"
image mila angry blush = "images/tr/sprites/angry-blush.png"
image mila normal = "images/tr/sprites/normal.png"
image mila sad = "images/tr/sprites/sad.png"
image mila sad blush = "images/tr/sprites/sad-blush.png"
image mila sad tears = "images/tr/sprites/sad-tears.png"
image mila smile = "images/tr/sprites/smile.png"
image mila smile blush = "images/tr/sprites/smile-blush.png"
image mila surprised = "images/tr/sprites/surprised.png"
image mila surprised blush = "images/tr/sprites/surprised-blush.png"

# Sprites - TWO
image side camille blush = "images/two/sprites/mc/side_female student 1 - blush.png"
image side camille happy = "images/two/sprites/mc/side_female student 1 - happy.png"
image side camille sad = "images/two/sprites/mc/side_female student 1 - sad.png"
image side camille surprised = "images/two/sprites/mc/side_female student 1 - surprised.png"
image side camille upset = "images/two/sprites/mc/side_female student 1 - upset.png"

image side camille test = "images/two/sprites/mc/side_female student 1 - happy.png"

image dave angry = "images/two/sprites/rc/boy a_casual_angry.png"
image dave confused = "images/two/sprites/rc/boy a_casual_confused.png"
image dave cry = "images/two/sprites/rc/boy a_casual_cry.png"
image dave flustered = "images/two/sprites/rc/boy a_casual_flustered.png"
image dave happy = "images/two/sprites/rc/boy a_casual_happy.png"
image dave nervous = "images/two/sprites/rc/boy a_casual_nervous.png"
image dave normal = "images/two/sprites/rc/boy a_casual_normal.png"
image dave sad = "images/two/sprites/rc/boy a_casual_sad.png"
image dave shocked = "images/two/sprites/rc/boy a_casual_shocked.png"

# Music
# All Challed In Scripts

# Sounds
# All Called In Scripts

# Music - Collection
# TBD

# Collection Starts Here

####################################################
init:
    define flash = Fade(.25, 0.0, .75, color="#fff")
####################################################

label start:

    scene dark sky cloudy with fade
    "Какую историю вы хотите прочитать?"

menu:

    "Они не слышат меня":
        jump tchm1

    "В ловушке":
        jump tr1

    "Странная":
        jump two1

label tchm1:

    "Это короткая история об одиноком человеке, который пошёл на прогулку."
    "Здесь вообще нет выборов."
    "Хотите прочитать именно её?"

menu:

    "Да":
        jump theycannothearme

    "Нет":
        jump start

label tr1:

    "Это история о человеке, который просыпается в тюремной камере на острове."
    "Его цель — сбежать и покинуть остров."
    "Хотите прочитать именно её?"

menu:

    "Да":
        jump trappedvn

    "Нет":
        jump start

label two1:

    "Это история о девушке, которая пытается признаться в чувствах своему возлюбленному."
    "Каждый выбор кардинально меняет вселенную, в которой она находится."
    "Хотите прочитать именно её?"

menu:

    "Да":
        jump theweirdone

    "Нет":
        jump start