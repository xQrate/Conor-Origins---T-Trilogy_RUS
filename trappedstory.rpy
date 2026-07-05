#Trapped VN

label trappedvn:

    play music "audio/tr/music/Strangeness.mp3"
    scene bg jail with fade

    "Я просыпаюсь внутри тюремной камеры, не понимая, как я сюда попал."
    "Я даже не помню, как меня зовут."
    "Никого вокруг. Похоже, я здесь совсем один."
    "Я решаю обыскать себя в поисках подсказок о своей личности."
    "Я засовываю руки в карманы и нахожу только пустой кошелёк."
    m "Ну, мне это ничем не поможет."
    "Мне удаётся подняться с пола и наконец начать искать выход."
    play sound "audio/tr/sound/Clank_1.mp3"
    "Я хватаюсь за прутья своей камеры и смотрю в коридор."
    "Всё, что я вижу — пустующая камера на другой стороне коридора."
    "Что мне делать?"

    menu:

        "Обыскать камеру":

            jump searchcell

        "Пошуметь":

            jump makesomenoise

label makesomenoise:
    "Я кричу, надеясь, что кто-нибудь придёт."
    "Шум продолжается, но никто даже не подходит."
    "Бесполезно."

label searchcell:
    "Думаю, мне стоит обыскать камеру."
    "Я поворачиваюсь и осматриваю камеру в поисках выхода."
    "Я вижу только кровать, раковину и унитаз."
    "Я даже проверяю под кроватью, но, как и ожидал, ничего не нахожу."
    "Я осматриваю каждый сантиметр унитаза и раковины."
    "Здесь нет ничего полезного."
    m "Хех. Не думаю, что они бы помогли мне выбраться отсюда."
    "Думаю, мне просто стоит сдаться."

    stop music fadeout 1.0

    "Я подхожу к кровати, сажусь, а затем ложусь."
    "Я смотрю в потолок, и что-то привлекает моё внимание."
    "Осмотревшись немного, я замечаю что-то вроде лестницы."
    m "Кто бы меня сюда ни посадил, он хреново справляется со своей работой."
    play music "audio/tr/music/Nighttime-Escape.mp3"
    "Я спрыгиваю с кровати и карабкаюсь по лестнице с поразительной скоростью."
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    "Я добираюсь до вершины и смотрю на то, что привлекло моё внимание несколько секунд назад."
    "Это странный узор из кругов."
    "Похоже, здесь нужно решить головоломку."

    menu:

        "Решить головоломку":
            jump solvepuzzle

        "Сдаться":
            jump giveup

label giveup:

    stop music fadeout 1.0
    play music "audio/tr/music/Devastation_Looping.mp3"

    m "Это выглядит слишком сложно."
    m "Я бы, наверное, не смог этого сделать."
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Left.mp3"
    play sound "audio/tr/sound/Footstep_Tile_Right.mp3"
    "Я спускаюсь обратно по лестнице и сажусь на кровать."
    m "Думаю, мне стоит привыкнуть к жизни здесь."
    m "…Меня тут хотя бы кормят?"
    "И затем я провёл остаток своей жизни в этой тюремной камере."
    $ achievement.grant("Prison_GiveUp")
    "ПЛОХАЯ КОНЦОВКА — Сгнить в тюрьме"
    return

label solvepuzzle:

    stop music fadeout 1.0
    play music "audio/tr/music/Puzzle-Game-3_Looping.mp3"
    m "Ладно. Я смогу это сделать."
    "Я начинаю возиться с головоломкой."
    "Сначала я немного злюсь, потому что не понимаю, что делать."
    "К счастью, вскоре я понимаю, что круги нужно просто установить в определённые позиции."
    "Я не уверен, сколько это заняло, но в конце концов я заканчиваю."
    m "Рад, что это закончилось."
    play sound "audio/tr/sound/Clank_1.mp3"
    "Когда я заканчиваю, с потолка падает маленький предмет."
    "Я бросаюсь вниз и подбираю его."
    "Это ключ."
    "Я сразу хватаю его и направляюсь к прутьям своей камеры."
    "С другой стороны есть замочная скважина."
    "Я вставляю ключ и…"

    menu:

        "Он открывается":

            jump itopens

        "Не тот ключ":

            jump wrongkey

label wrongkey:

    "Ключ не подошёл."
    m "Чёрт."
    m "Должно быть, есть что-то ещё, что я могу сделать."
    "Я продолжаю обыскивать камеру, надеясь найти что-нибудь, что поможет мне сбежать."
    "К сожалению, мне это не удаётся."
    "В итоге мне приходится провести остаток жизни в этой камере."
    $ achievement.grant("Wrong_Key")
    "ПЛОХАЯ КОНЦОВКА — Не тот ключ"
    return

label itopens:

    play sound "audio/tr/sound/Interior-Door_Lock.mp3"
    "Он открывается!"
    m "Слава Богу!"
    "Я открыл камеру и теперь могу сбежать."
    "Я бегу по коридорам, казалось бы, пустой тюрьмы."
    "Мне удаётся найти выход и выбраться."

    stop music fadeout 1.0
    play music "audio/tr/music/Blue-Ridge_Looping.mp3"
    scene bg forest cliff with fade
    $ achievement.grant("Prison_Escape")
    "Теперь я свободен… но я всё ещё понятия не имею, кто я."
    m "Ну, с одной задачей разобрались."
    m "Но что мне теперь делать?"
    "Где я вообще?"
    "Знает ли кто-нибудь, что это место существует?"
    u "Ты что, забыл, как двигаться?"
    m "…! Ай!"
    m "Э-э, нет. Я просто думал о чём-то…"
    m "Подожди… а ты кто?"
    show mila normal with dissolve
    "Какая-то женщина подходит ко мне."
    show mila smile with dissolve
    u "Мила. А ты?"
    m "…Я… не помню."
    show mila sad with dissolve
    mi "Не помнишь?"
    m "Нет, не помню."
    m "Я не так давно проснулся в тюремной камере."
    show mila surprised with dissolve
    mi "Значит, ты преступник?"
    m "Нет! Ну, надеюсь, что нет!"
    m "Там вообще никого не было."
    show mila sad with dissolve
    mi "Это странно."
    m "Эм… можно тебя кое о чём спросить?"
    show mila normal with dissolve
    mi "О чём?"
    m "Где мы?"
    show mila sad with dissolve
    mi "Не знаю."
    m "Блин. Реально помогла."
    "Ну, думаю, мне стоит…"

    menu:

        "Попросить её присоединиться":
            jump askhertojoinyou

        "Спросить о ней":
            jump askabouther

label askabouther:
    m "Почему ты здесь?"
    show mila sad blush with dissolve
    mi "Да… без понятия."
    m "Отлично. Теперь я никогда не узнаю, почему я здесь."
    show mila normal with dissolve
    mi "У тебя вообще есть куда возвращаться?"
    m "Это что должно значить?"
    show mila sad with dissolve
    mi "Ничего."
    show mila normal with dissolve
    mi "Раз мы ничего не знаем о том, что происходит, почему бы нам не поработать вместе, чтобы разобраться?"
    m "А почему бы и нет?"
    hide mila normal with dissolve

jump metmila

label askhertojoinyou:

    m "Почему бы тебе не присоединиться ко мне?"
    show mila normal with dissolve
    mi "Присоединиться к тебе?"
    m "Я ничего не знаю об этом месте, и я бы предпочёл не бродить в одиночку."
    show mila smile with dissolve
    mi "Хорошо."
    m "Ты ведь тоже хочешь уйти отсюда, да?"
    show mila sad blush with dissolve
    mi "А стоит ли вообще возвращаться?"
    m "Что ты имеешь в виду?"
    show mila sad with dissolve
    mi "Ничего. Не обращай внимания."
    hide mila sad with dissolve

label metmila:

    stop music fadeout 1.0
    play music "audio/tr/music/Calmer-Times-Ahead_Looping.mp3"
    scene bg forest with fade

    "Мы вдвоём отправляемся в путь, исследуя мир и пытаясь понять, куда нас занесло."
    "Солнце ярко светит на траву под нашими ногами."
    "Вокруг растёт несколько деревьев, а неподалёку есть вода."
    "Вокруг нас нет ни людей, ни животных, ни насекомых."
    "Кроме нас, здесь, кажется, нет ни одного живого существа."
    m "Здесь ничего нет."
    show mila sad with dissolve
    mi "Это странно."
    "Я смотрю вниз на траву, оглядывая пространство впереди."
    m "Всё, что я вижу — траву… и деревья."
    show mila normal with dissolve
    mi "Почему бы нам не разделиться, а потом рассказать друг другу, что мы нашли?"

    menu:

        "Разделиться":
            jump splitupwithmila

        "Остаться вместе":
            jump staywithmila

label staywithmila:
    $ achievement.grant("Mila_Together")
    m "П-почему бы нам не остаться вместе?"
    m "Мне всё ещё не по себе от мысли, что придётся идти одному."
    show mila smile with dissolve
    mi "Ой, ладно."
    hide mila smile with dissolve
    "Мы остаёмся вместе и осматриваем местность."
    "Похоже, мы заперты на каком-то острове."
    "У нас нет возможности уехать."
    "Если бы мы собрали ресурсы, то, наверное, смогли бы…"
    "Но будет ли то, что мы сделаем, достаточно прочным?"
    "Будет ли от этого вообще толк?"
    "Просто не знаю."

    jump backwithmila

label splitupwithmila:

    $ achievement.grant("Mila_Split")
    m "Да, звучит неплохо. Давай разделимся."
    show mila smile with dissolve
    mi "Хорошо. Встретимся позже."
    hide mila smile with dissolve
    "Мила убегает, а я иду в противоположном направлении."
    "Один я осматриваю округу."
    "Похоже, мы заперты на каком-то острове."
    "Если мы соберём ресурсы, то, наверное, сможем выбраться."
    "Но будет ли то, что мы сделаем, достаточно хорошим?"
    "Просто не знаю."
    "В конце концов мы снова встречаемся."
    show mila smile with dissolve
    mi "Нашёл что-нибудь интересное?"
    m "Мы застряли на острове."
    show mila normal with dissolve
    mi "Ага…"
    show mila sad with dissolve
    mi "Я, вообще-то, ничего полезного не нашла."

label backwithmila:

    m "Что ж, тогда мы застряли здесь."
    show mila sad tears with dissolve
    mi "Не говори так!"
    show mila angry with dissolve
    mi "Разве ты не хочешь выбраться отсюда?"
    m "А это вообще возможно?"
    show mila normal with dissolve
    mi "Просто нужно попробовать."
    m "Верно."
    show mila smile with dissolve
    mi "Почему бы нам не попробовать построить лодку или что-то в этом роде?"
    m "Понял."
    hide mila normal with dissolve
    scene bg outside night with fade
    stop music fadeout 1.0
    play music "audio/tr/music/Pond-at-Twilight_Looping.mp3"
    "Мы вдвоём ходили по острову в поисках материалов."
    "Однако мы не можем срубить деревья."
    "Словно это и не деревья вовсе."
    show mila sad blush with dissolve
    mi "Что ж, это разочаровывает."
    m "Да ладно, разберусь с этим завтра."
    show mila angry with dissolve
    mi "Ты не можешь сдаваться!"
    m "Я не говорю, что сдаюсь. Я просто говорю, что хочу спать."
    hide mila angry with dissolve
    scene bg dark jail with fade
    "После этих слов я ухожу и обнаруживаю себя залезающим в кровать в своей тюремной камере."
    scene bg beach day with fade
    "На следующее утро я просыпаюсь и выхожу на улицу, где нахожу Милу, сидящую у воды."
    m "Что ты делаешь?"
    show mila normal with dissolve
    mi "Думаю."
    m "О чём?"
    show mila sad blush with dissolve
    mi "О том, был ли в моей жизни когда-нибудь смысл."
    m "Уверен, что был."
    show mila sad tears with dissolve
    mi "Но я ведь так ничего и не добилась."
    m "Ну, я тоже не знаю, делал ли я что-то важное, но если ты не делала — ты можешь начать."
    show mila sad blush with dissolve
    mi "Да…"
    m "Так почему ты можешь помнить своё имя и всё такое, а я — нет?"
    show mila sad with dissolve
    mi "Хороший вопрос."
    m "А я вот… не могу вспомнить."
    show mila smile with dissolve
    mi "Хочешь, я тебе врежу по голове?"
    m "В реальной жизни так не работает."
    show mila normal with dissolve
    mi "Тогда давай вернёмся к делу."
    m "Что мы будем использовать?"
    show mila smile with dissolve
    mi "Просто придётся что-нибудь найти."
    hide mila smile with dissolve
    stop music fadeout 1.0
    play music "audio/tr/music/Mountainside_Looping.mp3"
    "Мы снова взялись за работу, пытаясь сбежать с острова."
    "Наши усилия не дают многого, как мы и ожидали."
    "Тем не менее, я рад, что могу провести это время с кем-то, а не быть один."
    "И я хотя бы на улице! Мне не придётся гнить в тюремной камере!"
    scene bg beach night with fade
    "Проходит несколько ночей, пока мы пытаемся построить лодку, чтобы сбежать с острова."
    "Поскольку ни у кого из нас нет большого опыта в строительстве, нам требуется целая вечность, чтобы сделать что-то, что выглядит способным выдержать нас обоих."
    "Я не уверен, сколько дней прошло, но в конце концов мы закончили."
    m "…Готово."
    show mila smile with dissolve
    mi "Ага."
    m "И уже темно."
    show mila normal with dissolve
    mi "Ещё как."

    menu:

        "Отправиться в путь":
            jump goanyways

        "Бросить Милу":
            jump leavemilabehind

        "Лечь спать":
            jump gotobed

label gotobed:

    m "Мы можем отправиться утром."
    show mila smile with dissolve
    mi "Хорошо."
    hide mila smile with dissolve
    stop music fadeout 1.0
    scene bg dark jail with fade
    "Я иду в кровать и засыпаю."
    scene bg jail with fade
    "В конце концов наступает утро."
    m "Не могу дождаться, чтобы уехать с Милой."
    scene bg forest path with fade
    "Я выхожу на улицу и ищу Милу."
    play music "audio/tr/music/On-Things-to-Come_Looping.mp3"
    "Но её нигде на острове нет."
    m "Мила?"
    m "Мила!?"
    m "ГДЕ ТЫ-!?"
    "Спустя то, что показалось часами, я понимаю, что она ушла."
    "Она ушла без меня."
    m "Я… не стоило тебе доверять."
    "И так остаток моих дней я провёл один на этом острове."
    $ achievement.grant("Mila_AbandonYou")
    "ПЛОХАЯ КОНЦОВКА — Брошен"
    return

label leavemilabehind:
    stop music fadeout 1.0
    "Я сталкиваю лодку в воду и тут же запрыгиваю."
    "Она начинает двигаться прежде, чем Мила успевает присоединиться."
    play music "audio/tr/music/Car-Theft-101.mp3"
    show mila angry with dissolve
    mi "Эй! Мы же строили её вместе!"
    m "Ха! Ты мне поверила!?"
    m "Как думаешь, почему я сидел в тюремной камере!?"
    show mila surprised with dissolve
    mi "Т-то есть!?"
    m "Всё верно! Я всё это время врал про потерю памяти!"
    show mila angry with dissolve
    mi "Как ты мог!?"
    m "Не забывай, тебя сослали на остров по той же причине, что и меня."
    show mila surprised blush with dissolve
    mi "Ты хочешь сказать-!?"
    m "Ты тоже преступница."
    hide mila surprised blush with dissolve
    "Я просто смеюсь, пока она становится всё меньше и меньше."
    "В конце концов я больше не вижу и не слышу её."
    "Я сбежал с острова и теперь свободен идти и совершать преступления, где захочу!"
    $ achievement.grant("Abandon_Mila")
    "КОНЦОВКА — Ты преступник"
    play music "audio/tr/music/Autumn-Changes_Looping.mp3"
    jump trappedcredits

label goanyways:
    stop music fadeout 1.0
    m "Давай просто отправимся."
    show mila normal with dissolve
    mi "Ты уверен? Уже стемнело."
    m "Да… нам просто нужно выбраться отсюда."
    show mila smile with dissolve
    mi "Хорошо. Я понимаю."
    hide mila smile with dissolve
    play music "audio/tr/music/Escape_Looping.mp3"
    "Мы вдвоём сталкиваем лодку в воду и запрыгиваем."
    "Вместе мы отправляемся в путь."
    play sound "audio/tr/sound/Wispy_Wind_1.mp3"
    scene bg white with flash
    "И тут вдруг вспышка."
    m "Что это, чёрт возьми, было!?"
    "Всё вокруг нас теперь белое."
    show mila surprised with dissolve
    mi "Ч-что происходит!?"
    hide mila surprised with dissolve
    "И затем я теряю сознание."

    stop sound fadeout 1.0
    stop music fadeout 1.0
    scene bg hospital with fade
    play music "audio/tr/music/Still-of-Morning_Looping.mp3"

    "Когда я открываю глаза, я оказываюсь на больничной койке."
    m "Где… я?"
    do "Поздравляю, ты прошёл."
    m "Прошёл… что?"
    do "Ты забыл? Ты сам выбрал участвовать в этом эксперименте."
    do "У тебя ничего не получалось в жизни, и ты захотел попробовать что-то новое."
    m "А, точно."
    m "Я пришёл сюда, потому что в моей жизни не было смысла."
    m "Ничего хорошего не происходило."
    m "Ничего не менялось."
    m "Всё оставалось прежним."
    m "Так… это было что-то вроде симуляции?"
    do "Да."
    do "И на данный момент ты закончил, так что думаю, я могу тебя отпустить… как ты сказал, тебя зовут?"
    m "…Точно… моё имя…"

    python:
        playername = renpy.input("Как тебя зовут?")
        playername = playername.strip()
        if playername == "":
            playername = "Аарон"

    p "[playername]."
    do "Заглядывай, если когда-нибудь захочешь поучаствовать в другом эксперименте."
    p "Я подумаю."
    "Произнося это, я выхожу за дверь."
    scene bg hospital hall with fade
    "Я выхожу из комнаты и вижу знакомое лицо."
    show mila smile with dissolve
    mi "Ты проснулся."
    p "Ты настоящая?"
    show mila normal with dissolve
    mi "Да."
    show mila smile with dissolve
    mi "Теперь мы можем узнать друг друга по-настоящему."
    $ achievement.grant("Trapped_RealEnding")
    "КОНЦОВКА — Симуляция окончена"
    hide mila smile with dissolve

label trappedcredits:
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/TrappedCredits.webm", delay=106, loops=0, stop_music=True)
    return
