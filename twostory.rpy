# Otome Game

label theweirdone:

    play music "audio/two/music/Spring Walk (Planets).mp3"

    scene bg school hallway with fade
    "Сегодня тот самый день, когда я скажу ему о своих чувствах!"
    "Я так долго держала это в себе."
    "И вот... пришло время открыться!"
    "А, вот и он!"
    "Но... что если я ему не нравлюсь?"
    "Что мне тогда делать?"
    c happy "(Так, Камилла. Ты справишься!)"
    play sound "audio/two/sound/pocket sound/shoes.mp3"
    "Я делаю глубокий вдох и подхожу к своему возлюбленному."
    show dave normal with dissolve
    "Мы учимся в нескольких классах вместе, и сколько бы я его ни знала, он всегда был ко мне добр."
    "К тому же, он такой классный!"
    "По крайней мере, для меня."
    show dave confused with dissolve
    play sound "audio/two/sound/voice/male/huh_1.wav"
    d "Что-то случилось?"
    c happy "Нет, всё в порядке!"
    show dave happy with dissolve
    d "Хорошо. Но тебе, наверное, не стоит просто стоять посреди коридора."
    c blush "Я э-э... извини."
    show dave normal with dissolve
    d "Прежде чем я уйду, хочу спросить."
    show dave confused with dissolve
    d "Тебе что-то нужно?"
    c blush "Да, вообще-то... я... э-э..."

    menu:

        "Попросить пройтись домой вместе":
            jump walkhomewithdave

        "Сделать комплимент его одежде":
            jump complimenthisclothes

        "Попытаться признаться":
            jump attemptconfession

        "Попрощаться":
            jump saygoodbye

# Walking Home Route
label walkhomewithdave:

    c blush "Т-ты не хочешь пройтись со мной до дома?"
    show dave happy with dissolve
    d "Ну, думаю, это не повредит."
    c happy "Спасибо."
    play sound "audio/two/sound/pocket sound/shoes.mp3"
    scene bg school gate with fade
    "Мы вдвоём выходим через главный вход."
    c surprised "(У меня получилось. И-и что мне теперь делать?)"
    show dave confused with dissolve
    d "Ты в порядке?"
    c surprised "Д-да. Я в порядке."
    show dave normal with dissolve
    d "Хорошо. На секунду я испугался, что тебе некомфортно."
    c sad "(Мне {i}и правда{/i} некомфортно...)"
    hide dave normal with dissolve
    stop music fadeout 1.0
    play music "audio/two/music/Let's Go To Town.mp3"
    scene bg town day with fade
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Между нами повисает неловкая тишина, пока мы покидаем кампус и идём в город."
    c sad "(Давай же... скажи что-нибудь.)"
    c happy "(Знаю... почему бы мне не пойти куда-нибудь с ним...?)"
    c blush "(Подожди... если я это сделаю, это будет считаться свиданием?)"
    c sad "(Куда нам пойти?)"
    c blush "Т-ты не хочешь пойти куда-нибудь со мной?"
    show dave normal with dissolve
    d "Мне некуда спешить, так что почему бы и нет?"
    c happy "Тогда как насчёт..."

    menu:
        "Пойти в парк":
            jump gotopark

        "Пойти в книжный магазин":
            jump bookstore

#Park#
label gotopark:
    c happy "Парка?"
    show dave happy with dissolve
    d "Звучит неплохо."
    show dave normal with dissolve
    d "Я всё равно давно там не был."
    "Мы вдвоём идём в парк."
    "Только мы вдвоём."
    "По мере приближения к месту назначения я чувствую, как моё сердце бешено колотится."
    stop music fadeout 1.0
    play music "audio/two/music/Late Lunch.mp3"
    scene bg park with fade
    "Когда мы приходим в парк, он кажется пустым."
    c surprised "Здесь никого..."
    play sound "audio/two/sound/voice/male/huh_3.wav"
    show dave confused with dissolve
    d "Это проблема, что здесь никого нет?"
    c blush "Я э-э... нет, не думаю."
    c sad "(Раз уж я здесь, что нам вообще делать?)"
    show dave normal with dissolve
    d "Итак... чем ты занимаешься в последнее время?"
    play sound "audio/two/sound/voice/female/01-what.wav"
    c surprised "Что!?"
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    show dave shocked with dissolve
    d "Ты кажешься рассеянной. Что-то беспокоит?"
    c happy "Нет. Нисколько."
    c happy "Я просто рада, что мы смогли..."
    c happy "(...что мы смогли побыть здесь вместе.)"
    show dave confused with dissolve
    d "...?"
    c blush "..."
    hide dave confused with dissolve
    c sad "(Ч-что мне делать?)"
    c sad "(Я даже не знаю, что мне говорить!)"

    menu:

        "Собирать мусор":
            jump pickuptrash

        "Играть в догонялки":
            jump playtag

label pickuptrash:
    "Не успеваю опомниться, как уже подбираю мусор с земли."
    show dave confused with dissolve
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    d "Что ты делаешь?"
    c upset "Убираюсь."
    c upset "Людям нравится просто разбрасывать мусор где попало."
    show dave normal with dissolve
    d "Хочешь, я помогу?"
    c happy "Буду признательна."
    "И вот так мы вдвоём начали собирать мусор в парке."
    "Никто из нас не проронил ни слова, пока мы старались привести место в порядок."
    "Через некоторое время мы остановились."
    show dave nervous with dissolve
    play sound "audio/two/sound/voice/male/Yeah_positive.wav"
    d "Что ж, парк стал чище, чем раньше..."
    c happy "Ага..."
    show dave normal with dissolve
    d "Мне правда пора идти."
    c sad "Ты уже уходишь?"
    show dave sad with dissolve
    d "Я не могу задерживаться слишком допоздна."
    c sad "(Стоит ли мне всё-таки сказать?)"
    c happy "(Мы уже здесь вместе, так что можно и попробовать.)"
    c blush "Эм... прежде чем ты уйдёшь, я хочу тебе кое-что сказать."
    show dave flustered with dissolve
    d "И что же это...?"
    c happy "Я просто хотела, чтобы ты знал, что я ценю, что ты проводишь\nсо мной время!"
    show dave happy with dissolve
    d "Без проблем. С радостью повторю как-нибудь."
    c happy "Да, я тоже."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    hide dave happy with dissolve
    "И затем он уходит."
    c blush "(Подожди... я так и не призналась!)"
    c sad "(Чёрт.)"
    c happy "(Но всё же, думаю, это лучше, чем ничего.)"
    c happy "(Надеюсь, я смогу сделать из этого что-то большее.)"
    $ achievement.grant("Missed_Opportunity")
    "КОНЦОВКА — Всё ещё есть шанс"
    jump twocredits

label playtag:
    c blush "Хочешь поиграть в догонялки?"
    play sound "audio/two/sound/voice/male/huh_3.wav"
    show dave confused with dissolve
    d "...В догонялки?"
    c sad "Прости. Не стоило спрашивать."
    c upset "Мы уже слишком взрослые для таких игр."
    show dave flustered with dissolve
    d "Н-нет, я не против."
    show dave nervous with dissolve
    d "Я давно ничего подобного не делал."
    c happy "Значит, ты хочешь поиграть?"
    show dave happy with dissolve
    d "Давай."
    show dave normal with dissolve
    d "Но я хочу бегать первым."
    play sound "audio/two/sound/voice/female/01-okay.wav"
    c happy "Хорошо."
    show dave happy with dissolve
    d "Тебе меня не догнать!"
    hide dave with dissolve
    "И затем он убегает."
    play sound "audio/two/sound/voice/female/02-hey.wav"
    c surprised "Эй, подожди!!!"
    stop music fadeout 1.0
    play music "audio/two/music/fruitsparfait.mp3"
    play sound "audio/two/sound/voice/female/01-anime gasp.wav"
    c surprised "(Ого... он быстрый.)"
    "Я продолжаю бежать за Дэйвом, надеясь его догнать."
    "Но он слишком быстрый...!!"
    "У меня кончается дыхание, и я останавливаюсь."
    "Смотрю вперёд и вижу, что он всё ещё бежит."
    c sad "Мне всё равно придётся его догонять, да?"
    scene bg children park with fade
    play sound "audio/two/sound/voice/female/01-what.wav"
    c sad "(Его нет и здесь?)"
    c surprised "(Куда же он делся?)"
    "Мои поиски продолжаются, но мне никак не удаётся его найти."
    scene bg market with fade
    stop music fadeout 1.0
    play music "audio/two/music/London's Death.mp3"
    "Куда бы я ни посмотрела, его нигде нет."
    c sad "(Почему я нигде не могу его найти?)"
    "К счастью, мне удаётся взять себя в руки."
    c happy "Уверена, увижу его завтра в школе."
    "И затем я просто пошла домой."
    scene bg kitchen with fade
    "Пока я готовлю ужин, я слышу работающее ТВ."
    "Сначала я не обращаю особого внимания, но затем слышу то, что мне не нравится."
    tv "Он пропал. Его родители говорят, что он даже не приходил домой после школы."
    "Я в ужасе."
    "Но несмотря на это, я продолжаю слушать."
    "Становится ясно, что речь идёт о Дэйве... и он пропал."
    "Никто не может с ним связаться, и никто не знает, где он."
    c sad "Н-нет."
    scene bg town day with fade
    "Следующие несколько дней я провожу в его поисках."
    "Я всё ещё не нашла его, но я не собираюсь сдаваться."
    "Надеюсь, однажды мы снова увидимся."
    $ achievement.grant("Dave_Disappears")
    "КОНЦОВКА — Исчез"
    jump twocredits

#Book Store#
label bookstore:
    c surprised "Книжный магазин...?"
    show dave normal with dissolve
    d "Ты много читаешь?"
    c blush "Д-да."
    show dave happy with dissolve
    d "Что именно ты читаешь?"
    c blush "Н-ничего такого. А ты?"
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    show dave flustered with dissolve
    d "О, знаешь... обычные вещи."
    c surprised "Например...?"
    play sound "audio/two/sound/voice/male/Ahh_1.wav"
    show dave happy with dissolve
    d "Да, пойдём!"
    show dave nervous with dissolve
    d "Мне всё равно нужно кое-что забрать."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    hide dave nervous with dissolve
    "Всё стихает, пока мы идём в магазин."
    play sound "audio/two/sound/pocket sound/dooropen.mp3"
    stop music fadeout 1.0
    play music "audio/two/music/Late Lunch.mp3"
    scene bg book store with fade
    c happy "Итак... что ты хотел забрать?"
    show dave flustered with dissolve
    d "Э-э... да."
    hide dave with dissolve
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "И затем он убегает вглубь магазина."
    play sound "audio/two/sound/voice/female/02-hey.wav"
    c surprised "Эй, подожди!!!"
    "Я бегу за ним."
    c sad "(Он просто стоит и смотрит на что-то...)"
    c happy "Так ты нашёл то, что искал?"
    show dave shocked with dissolve
    d "Камилла, когда ты успела прийти!?"
    c sad "О чём ты? Я была здесь всё время."
    play sound "audio/two/sound/voice/male/Umm_1.wav"
    show dave nervous with dissolve
    d "Б-была?"
    c happy "Эй, тебе не нужно скрывать от меня то, что тебе\nинтересно."
    show dave flustered with dissolve
    d "Эм... спасибо."
    show dave nervous with dissolve
    d "Но того, что я искал, здесь нет."

    menu:
        "Найти что-то своё":
            jump whatyouareinto

        "Посмотреть, что нравится ему":
            jump seewhathelikes

label whatyouareinto:
    c sad "Прости."
    play sound "audio/two/sound/voice/male/Clears Throat.wav"
    show dave normal with dissolve
    d "Нет, всё в порядке."
    show dave happy with dissolve
    d "А ты?"
    play sound "audio/two/sound/voice/female/02-what.wav"
    c surprised "А?"
    show dave normal with dissolve
    d "Есть что-то, что тебе интересно?"
    c happy "Думаю, мне нравятся... романтические манги."
    show dave nervous with dissolve
    d "Что-нибудь читала в последнее время?"
    c sad "Нет. Я давно ничего не читала."
    show dave normal with dissolve
    d "Понятно."
    "Я осматриваю ассортимент и нахожу то, что когда-то читала."
    "Это популярная манга для девушек."
    "Я тянусь к книге, и в этот момент чья-то рука оказывается там же."
    stop music fadeout 1.0
    play music "audio/two/music/Pug And Walk.mp3"
    c surprised "Ты такое читаешь?"
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave shocked with dissolve
    d "Я-Я просто хотел посмотреть, что это такое!"
    show dave flustered with dissolve
    d "Так тебе такое нравится?"
    c happy "Я читала эту мангу постоянно."
    show dave normal with dissolve
    d "Круто."
    "Затем всё замолкает."
    c sad "(Почему вдруг стало неловко?)"
    show dave happy with dissolve
    d "Нашла то, что хотела?"
    c happy "Э-э... да, возьму вот это."
    show dave normal with dissolve
    d "Я заплачу за тебя."
    c happy "Не стоит..."
    show dave happy with dissolve
    d "Нет, я хочу."
    c blush "Ну, если ты хочешь..."
    show dave normal with dissolve
    d "Решено."
    play sound "audio/two/sound/voice/female/02-okay.wav"
    c blush "Если хочешь... можешь тоже почитать."
    show dave shocked with dissolve
    d "С-с чего ты взяла, что мне такое интересно!?"
    c happy "Тебе не нужно это от меня скрывать."
    play sound "audio/two/sound/voice/male/Sigh of relief_1.wav"
    show dave normal with dissolve
    d "Я подумаю."
    hide dave normal with dissolve
    "Как он и сказал, Дэйв платит за книгу."
    "Мы выходим и в конце концов начинаем читать её вместе."
    "Я была немного удивлена, что ему нравится такое."
    "Но меня это совершенно не беспокоит."
    "Я просто счастлива, что могу проводить с ним время."
    $ achievement.grant("Good_Friend")
    "КОНЦОВКА — Манга на всю жизнь"
    jump twocredits

label seewhathelikes:
    c happy "Итак, что тебе интересно?"
    show dave flustered with dissolve
    play sound "audio/two/sound/voice/male/Umm_2.wav"
    d "Ну... это типа... э-э..."
    stop music fadeout 1.0
    play music "audio/two/music/Pug And Walk.mp3"
    c surprised "Это что-то непристойное?"
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    show dave shocked with dissolve
    d "Не совсем."
    c blush "Я не против, если тебе такое нравится..."
    play sound "audio/two/sound/voice/male/Frustration_2.wav"
    show dave normal with dissolve
    d "Никто не любит извращенцев."
    c sad "Тогда что?"
    show dave nervous with dissolve
    play sound "audio/two/sound/voice/male/Umm_1.wav"
    d "В-всякое."
    c sad "Почему ты так смущаешься?"
    c happy "Я не буду тебя осуждать."
    show dave flustered with dissolve
    d "Просто не нормально для такого как я читать подобное."
    "Он поворачивается к полке."
    "В следующее мгновение его рука оказывается на чём-то знакомом мне."
    "Это популярная манга для девушек, которую я когда-то читала."
    c happy "Я такое раньше постоянно читала."
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    show dave nervous with dissolve
    d "Но это же странно?"
    c upset "Что странно?"
    show dave normal with dissolve
    d "Такому как я не стоит читать подобное. Я вообще не целевая аудитория."
    stop music fadeout 1.0
    play music "audio/two/music/Dear Childhood Friend.mp3"
    c sad "Разве это имеет значение?"
    c blush "Ты можешь любить то, что хочешь, даже если это для девушек!"
    play sound "audio/two/sound/voice/male/Huh_3.wav"
    show dave shocked with dissolve
    d "Не так громко!"
    c sad "Прости, я не хотела кричать."
    show dave flustered with dissolve
    d "Но... спасибо, наверное."
    c happy "Не позволяй тому, что считается \"нормальным\", мешать\nтебе наслаждаться тем, что нравится."
    show dave nervous with dissolve
    d "Спасибо, но я был бы признателен, если бы ты никому об этом не рассказала."
    c happy "Не расскажу."
    show dave happy with dissolve
    d "Хорошо, я пойду заплачу!"
    "Он платит за книгу, и мы выходим."
    scene bg park with fade
    hide dave happy with dissolve
    "Мы идём в парк и читаем мангу вместе."
    "До этого у меня никогда не было кого-то, с кем можно было бы так проводить время."
    "Могу сказать одно: даже если мы сейчас просто друзья, я хочу, чтобы это продолжалось."
    "Я действительно счастливее всего в жизни."
    $ achievement.grant("Manga_Friendship")
    "КОНЦОВКА — Друзья по манге"
    jump twocredits

# Compliment Route
label complimenthisclothes:
    c blush "Что ж..."
    show dave sad with dissolve
    d "Какая-то проблема?"
    c sad "О нет, совсем нет."
    c blush "Я просто хотела сказать..."
    stop music fadeout 1.0
    c surprised "Мне нравится твоя рубашка!"
    show dave shocked with dissolve
    play sound "audio/two/sound/voice/male/Huh_2.wav"
    d "А!? "
    show dave nervous with dissolve
    d "О, эм... спасибо?"
    show dave normal with dissolve
    d "Раз ты здесь, можно попросить совета?"
    c happy "Совета о чём?"
    show dave flustered with dissolve
    play sound "audio/two/sound/voice/male/Umm_1.wav"
    d "Тут есть одна девушка, и..."
    c blush "...И...?"
    play music "audio/two/music/Broken Heart.mp3"
    show dave nervous with dissolve
    d "Она мне нравится, но я не знаю, что делать."

    menu:
        "Найти его возлюбленную":
            jump findcrush

        "Дать совет":
            jump giveadvice

#Find Crush
label findcrush:

    c happy "Кто та девушка, что тебе нравится?"
    show dave normal with dissolve
    d "Это секрет."
    c sad "Если не скажешь, я не смогу помочь."
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave flustered with dissolve
    d "Это нечестно."
    c upset "Ещё как честно."
    show dave normal with dissolve
    d "Ладно. Мне нравится Джоли."
    show dave nervous with dissolve
    d "Она в нашем классе."
    c happy "Понятно."
    c happy "Почему бы тебе не попробовать с ней поговорить и посмотреть, куда это приведёт?"
    c sad "Прости, если не очень помогаю."
    c upset "У меня не так уж много опыта в таких делах."
    show dave happy with dissolve
    d "Всё нормально. Я рад, что ты пытаешься помочь."
    show dave normal with dissolve
    d "Мне пора идти. Увидимся позже."
    c happy "Ага."
    hide dave normal with dissolve
    "И затем он уходит."
    "Когда я поворачиваюсь, чтобы пойти в другую сторону, я не могу сдержать слёзы."
    "Я смотрю вниз, не зная, что делать."
    c sad "(Ему нравится другая...)"
    c happy "(Почему бы мне не пойти найти её?)"
    c happy "(Тогда я смогу что-то с этим сделать!)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    stop music fadeout 1.0
    scene bg classroom with fade
    play sound "audio/two/sound/pocket sound/classroomdoor.mp3"
    "Я иду в наш класс, и, как ни странно, Джоли всё ещё там."
    c happy "Эй, можно поговорить?"
    j "Это важно?"
    c sad "Очень важно."
    j "Хорошо. Что ты хотела обсудить?"

    menu:
        "Устранить соперницу":
            jump erasecompetition

        "Смириться с судьбой и двигаться дальше":
            jump giveupondaveandletjoliehavehim

label erasecompetition:

    c surprised "Я не хочу его отпускать."
    j "О чём ты вообще?"
    c upset "Я не позволю тебе его забрать!"
    play music "audio/two/music/Killer Machine.mp3"
    "Я достаю нож и пытаюсь ударить Джоли."
    c upset "Дэйв мой!"
    j "Т-тебе нравится Дэйв?"
    c upset "Ты не можешь его получить!"
    "Я замахиваюсь снова."
    "Промахиваюсь."
    c sad "Почему ты не можешь просто стоять смирно и дать мне тебя убить?"
    c happy "Так было бы гораздо проще для нас обеих."
    "Когда я замахиваюсь снова, кто-то хватает меня."
    show dave angry with dissolve
    play sound "audio/two/sound/voice/male/Frustration_2.wav"
    d "Что за чёрт ты творишь!?"
    j "Она пыталась меня убить!"
    c upset "Она врёт!"
    stop music fadeout 1.0
    play music "audio/two/music/Broken Heart.mp3"
    show dave sad with dissolve
    d "Это ложь. Я подслушал кое-что в этом классе."
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave nervous with dissolve
    d "Правда в том, что я всё это время знал, что с тобой что-то не так."
    c surprised "Ч-что!?"
    show dave normal with dissolve
    d "Правда в том, что я не настоящий ученик этой школы."
    show dave angry with dissolve
    play sound "audio/two/sound/voice/male/Clears Throat.wav"
    d "Я на самом деле под прикрытием полицейский, и ты арестована!"
    "Прежде чем я успеваю сбежать, он заковывает мне руки."
    "Я плачу, расстроенная тем, что не смогла убить свою цель."
    "И теперь тот, кого я любила, отправляет меня в тюрьму."
    "Это худший день в моей жизни."
    $ achievement.grant("Got_Arrested")
    "КОНЦОВКА — Под арестом"
    jump twocredits

label giveupondaveandletjoliehavehim:
    play music "audio/two/music/I'm Home.mp3"
    c sad "Дело в Дэйве."
    j "Дэйве? А что с ним?"
    c happy "Ты ему нравишься."
    j "Ч-что?"
    c happy "Ты ведь тоже его любишь, да?"
    j "Откуда ты знаешь?"
    c sad "Потому что я наблюдала за Дэйвом."
    j "Ты хочешь сказать...?"
    c upset "Да..."
    j "Но что насчёт тебя?"
    c happy "Со мной всё будет в порядке."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "И вот тогда я вышла из класса."
    scene bg town day with fade
    "Я ухожу из школы и направляюсь домой."
    scene bg kitchen with fade
    "Что ж, вот и всё."
    "Я отказалась от Дэйва."
    "Похоже, это было не суждено."
    "Примерно через месяц я смогла это пережить."
    "Я смогла двигаться дальше."
    $ achievement.grant("Jolie_Wins")
    "КОНЦОВКА — Двигаемся дальше"

    jump twocredits

#Give Advice
label giveadvice:
    c happy "Ну, если она тебе нравится, почему бы тебе с ней не поговорить?"
    c happy "Если узнаешь её получше, то, может, сможешь начать с ней встречаться?"
    c sad "Прости, если не очень помогаю."
    c upset "У меня не так уж много опыта в таких делах."
    show dave happy with dissolve
    play sound "audio/two/sound/voice/male/Ahh_2.wav"
    d "Нет, всё в порядке."
    show dave normal with dissolve
    d "Я рад, что ты пытаешься помочь."
    play sound "audio/two/sound/voice/female/02-see ya later.wav"
    c happy "Ну, увидимся завтра тогда."
    c happy "Расскажи, как всё прошло!"
    play sound "audio/two/sound/voice/male/Yeah_positive.wav"
    show dave happy with dissolve
    d "Ага."
    hide dave with dissolve
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "И затем он исчезает в коридоре."
    "Я разворачиваюсь и иду в противоположном направлении, по щекам медленно текут слёзы."
    scene bg outside school with fade
    "Я даже не могу поднять взгляд."
    "Что мне вообще теперь делать?"
    "Я никогда так не чувствовала себя ни к кому, кроме него."
    "И теперь это невозможно."
    "Он любит другую, а я... помогла ему с этим."
    "Что же мне делать?"

    menu:
        "Попытаться двигаться дальше":
            jump trytomoveon

        "Не могу больше продолжать":
            jump cannotkeepgoing

label trytomoveon:
    stop music fadeout 1.0
    play music "audio/two/music/Sundial Hill.mp3"
    "Ладно, всё сложилось не так, как мне хотелось."
    "Но это не конец света."
    "Я знаю, что смогу это пережить."
    c happy "(Я в порядке!)"
    "С этой решимостью я ухожу из школы и иду домой."
    scene bg town day with fade
    c sad "(Я правда в порядке?)"
    c upset "(Будет ли всё хорошо, если я позволю ему быть с кем-то другим?)"
    c sad "(Нет, хватит. Перестань думать так негативно!)"
    c happy "(Уверена, я найду кого-то другого.)"
    c surprised "(...Наверное.)"
    "В конце концов я добралась до дома."
    scene bg park with fade
    play music "audio/two/music/The Land Of Light.mp3"
    "Прошло несколько месяцев с тех пор, как я отказалась от Дэйва."
    "Я всё ещё не нашла никого нового, но я пережила свои чувства."
    "Сейчас я с нетерпением жду того, что готовит мне будущее."
    c surprised "(Сегодня здесь как-то тихо.)"
    c happy "(Но, может, в этом и прелесть этого места.)"
    "Если вам интересно, что стало с Дэйвом, у него всё сложилось хорошо."
    "Он смог быть со своей возлюбленной, и они очень счастливы вместе."
    "Со временем я стала видеться с ним всё реже."
    "Я уже не думаю о нём так много, как раньше."
    "Но в последнее время жизнь стала немного скучной."
    "Что же мне делать дальше?"
    $ achievement.grant("Moved_On")
    "КОНЦОВКА — Нужно найти кого-то другого"
    jump twocredits

label cannotkeepgoing:
    stop music fadeout 1.0
    play music "audio/two/music/London's Death.mp3"
    c sad "(Я не могу больше продолжать.)"
    c upset "(Если Дэйв любит другую, я ничего не могу с этим поделать.)"
    c sad "(Пора сдаться... во всём.)"
    scene bg town day with fade
    "Я ухожу из школы в город."
    c surprised "(Стоит ли вообще идти домой?)"
    stop music fadeout 1.0
    play music "audio/two/music/Broken Heart.mp3"
    "Это последнее, что я увижу."
    "Я не проживу больше ни дня."
    "Прощай, мир."
    "Это конец."
    scene bg hospital with fade
    "Я просыпаюсь в больнице."
    "Дни проходят, пока я здесь."
    "Я не помню ничего из того, что было."
    "Какой вообще была моя жизнь до этого?"
    show dave cry with dissolve
    play sound "audio/two/sound/voice/male/Sigh of relief_1.wav"
    d "Как ты себя чувствуешь?"
    "Я не знаю, кто он, но он приходит каждый день."
    "Кто он и почему ему есть дело?"
    hide dave cry with dissolve
    "Дни идут, и с ними я всё больше хочу быть с ним."
    scene bg town day with fade
    stop music fadeout 1.0
    "Гораздо позже меня выписывают из больницы."
    "Я всё ещё не знаю, какой была моя прежняя жизнь."
    "Я просто рада, что у меня есть такой друг, как Дэйв."
    $ achievement.grant("Dave_Cares")
    "КОНЦОВКА — Новая жизнь?"
    jump twocredits

# Confession Route
label attemptconfession:
    c blush "Я просто хотела сказать тебе, что..."
    c blush "Я эм..."
    stop music fadeout 1.0
    show dave nervous with dissolve
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    d "Подожди."
    show dave shocked with dissolve
    d "О, чёрт! Нам нужно свалить отсюда!"
    c suprised "Подожди, я-"
    play sound "audio/two/sound/pocket sound/shoes.mp3"
    "Он хватает меня за руку и утаскивает за собой."
    hide dave shocked with dissolve
    scene bg school gate with fade
    play music "audio/two/music/fruitsparfait.mp3"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    c surprised "К-куда мы идём?"
    "Дэйв не отвечает и просто продолжает тащить меня за собой."
    scene bg town day with fade
    c sad "От чего мы вообще бежим?"
    "Всё ещё без ответа."
    scene bg park with fade
    show dave normal with dissolve
    play sound "audio/two/sound/voice/male/Sigh of relief_2.wav"
    d "Здесь мы будем в безопасности. Наверное."
    stop music fadeout 1.0
    c sad "Эм..."

    menu:
        "Остаться с ним":
            jump staywithdave

        "Убежать":
            jump runawayfromdave

#Stay With Dave
label staywithdave:
    c sad "Что происходит, Дэйв?"
    c upset "От чего мы убегаем?"
    c sad "Что вообще случилось?"
    "Всё ещё без ответа."
    c happy "Ладно. Я останусь с тобой."
    show dave happy with dissolve
    play sound "audio/two/sound/voice/male/Sigh of relief_1.wav"
    d "Хорошо."
    c surprised "Однако..."

menu:

    "Не задавать вопросов":
        jump accepthim

    "Спросить, что происходит":
        jump askwhatisgoingon

label accepthim:
    c sad "(Я понятия не имею, что происходит, но уверена, что всё будет\nв порядке.)"
    c surprised "(...Наверное.)"
    play music "audio/two/music/Sundial Hill.mp3"
    show dave nervous with dissolve
    d "Похоже, мы одни."
    c blush "Э-э... да."
    c happy "Похоже на то."
    c happy "Раз уж мы здесь, что будем делать?"
    show dave normal with dissolve
    d "Просто не делай ничего, что привлечёт к нам внимание."
    c sad "Но мы же одни..."
    show dave nervous with dissolve
    d "Никогда не знаешь, когда кто-то появится."
    show dave sad with dissolve
    d "Хотя, похоже, я только что притащил тебя сюда."
    show dave shocked with dissolve
    d "Ты, наверное, в замешательстве."
    c blush "Может быть, немного..."
    show dave normal with dissolve
    d "Думаю, мне стоит объяснить."
    show dave nervous with dissolve
    d "Несколько лет назад я ввязался во что-то."
    show dave sad with dissolve
    d "Тогда я постоянно ввязывался в драки."
    show dave angry with dissolve
    d "Это дошло до того, что никто не хотел со мной связываться."
    show dave sad with dissolve
    d "Но мне надоела такая жизнь, и я завязал."
    show dave normal with dissolve
    d "И раз я больше не тот крутой парень, несколько бандитов охотятся за мной."
    c sad "Ох... мне жаль."
    show dave nervous with dissolve
    d "За что ты извиняешься?"
    show dave sad with dissolve
    d "Но я бы хотел, чтобы они отстали."
    stop music fadeout 1.0
    scene bg kitchen with fade
    "Прошло несколько дней, а Дэйв всё ещё бегал."
    "К счастью, большинство бандитов, которые охотились за ним, попали в передряги."
    "Так что большинство из них теперь за решёткой."
    "Тем не менее, он всё ещё немного нервничает, когда я его вижу."
    "Клянусь... я сделаю всё, что потребуется, чтобы уберечь его."
    "Что бы мне ни пришлось сделать!"
    $ achievement.grant("Dave_IsRunning")
    "КОНЦОВКА — Во что бы то ни стало"
    jump twocredits

label askwhatisgoingon:
    c sad "Дэйв, я бы хотела знать правду."
    show dave sad with dissolve
    d "Думаю, я не могу оставить тебя в неведении."
    play music "audio/two/music/Junk Place.mp3"
    c upset "Ты ведь ничего плохого не сделал?"
    show dave normal with dissolve
    d "Только если прибытие на эту планету — это плохо."
    c surprised "О чём ты говоришь?"
    show dave sad with dissolve
    d "Правда в том, что я не человек. Я не с этой планеты."
    play sound "audio/two/sound/voice/female/02-anime gasp.wav"
    c surprised "Т-ты не с этой планеты?"
    show dave nervous with dissolve
    d "Нет. Поэтому они и охотятся за мной."
    show dave sad with dissolve
    d "Они не хотят, чтобы я был здесь."
    show dave cry with dissolve
    d "Для них я не более чем монстр."
    c upset "Но ты не монстр!"
    show dave normal with dissolve
    play sound "audio/two/sound/voice/male/Sigh of relief_1.wav"
    d "Спасибо, но... это правда нормально?"
    c sad "Д-да, нормально."
    c happy "Я приняла решение."
    play sound "audio/two/sound/voice/female/02-i love you (confession).wav"
    c blush "Я давно тебя люблю."
    c blush "И это... не изменит моих чувств."
    c happy "Я всё ещё хочу быть с тобой."
    show dave shocked with dissolve
    d "...!"
    show dave nervous with dissolve
    d "Теперь я даже не знаю, что сказать."
    c sad "Прости."
    show dave normal with dissolve
    d "Не извиняйся. Это я всё сделал странным."
    show dave happy with dissolve
    d "Не хочешь... пойти со мной?"
    $ achievement.grant("Went_WithDave")
    "КОНЦОВКА — Ушла с Дэйвом"
    jump twocredits

#Run Away From Dave
label runawayfromdave:

    c sad "Я не могу так."
    show dave sad with dissolve
    d "Что не можешь?"
    c upset "Я понятия не имею, что происходит!!!"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Не успеваю опомниться, как уже бегу прочь от Дэйва."
    show dave shocked with dissolve
    d "Камилла, подожди!"
    hide dave shocked with dissolve
    "Но я не стала ждать. Я просто продолжала бежать."
    play music "audio/two/music/discomfort.mp3"
    scene bg children park with fade
    "Мне удалось оторваться от него."
    c sad "(Что теперь?)"
    c upset "(Я хотела сегодня признаться, но...)"
    c surprised "(Почему он ведёт себя так странно!?)"
    "Я слышу, что кто-то бежит в мою сторону."
    c surprised "(Мне тоже нужно бежать...)"
    "Но мои ноги не двигаются."
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave angry with dissolve
    d "Почему ты убегаешь?"
    c sad "Прости."
    show dave nervous with dissolve
    play sound "audio/two/sound/voice/male/Umm_1.wav"
    d "Что тебя беспокоит?"


menu:
    "Рассказать правду":
        jump tellthetruth

    "Солгать":
        jump lietodave

label tellthetruth:
    stop music fadeout 1.0
    c sad "Ну, ты немного меня пугаешь."
    show dave normal with dissolve
    d "Что ж, наверное, я и правда убежал как-то внезапно."
    play music "audio/two/music/Arukas Load.mp3"
    show dave sad with dissolve
    d "Прости за это, так что я расскажу тебе, что происходит."
    show dave nervous with dissolve
    d "Я должен моему другу денег и оставил кошелёк дома."
    play sound "audio/two/sound/voice/female/01-why.wav"
    c sad "Почему ты просто не сказал ему?"
    show dave normal with dissolve
    d "Он становится немного страшным, когда кто-то забывает про долг."
    show dave nervous with dissolve
    d "Просто отдам ему, когда заберу кошелёк."
    show dave normal with dissolve
    d "У тебя ведь было что-то, что ты хотела мне сказать?"
    c surprised "Точно, я чуть не забыла."
    c blush "Эм... ну..."
    show dave nervous with dissolve
    d "Да?"
    play sound "audio/two/sound/voice/female/02-i love you (confession).wav"
    c blush "Я просто хочу сказать, что... ты мне нравишься."
    show dave flustered with dissolve
    d "Н-нравлюсь?"
    c blush "Да. Я хочу всегда быть с тобой."
    hide dave flustered with dissolve
    scene bg town day with fade
    "К моему удивлению, Дэйв действительно принял моё признание."
    "Мы встречаемся уже два месяца."
    "И я счастливее, чем когда-либо за долгое время."
    show dave normal with dissolve
    d "Если не поторопишься, я уйду без тебя."
    c surprised "Эй! Я знаю, что поздно проснулась, но без тебя мне будет одиноко."
    show dave nervous with dissolve
    d "Это всего на пару минут."
    c happy "Эти пару минут будут очень одинокими!"
    "И наши дни продолжились в том же духе. Я хочу, чтобы так было всегда."
    $ achievement.grant("Actually_Confess")
    "КОНЦОВКА — Всё получилось"
    jump twocredits

label lietodave:
    play music "audio/two/music/Small March.mp3"
    c surprised "Я просто вспомнила, что мне нужно кое-что сделать дома!"
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave normal with dissolve
    d "О, тогда не буду тебя задерживать."
    c blush "Э-э, да."
    play sound "audio/two/sound/voice/female/03-see ya later.wav"
    c happy "Увидимся завтра."
    show dave happy with dissolve
    d "Будь осторожна по дороге."
    c happy "Буду."
    hide dave with dissolve
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "И с этими словами Дэйв просто уходит."
    "Я вздыхаю."
    c sad "(Что ж, это было неловко.)"
    c happy "(Я всегда могу попробовать снова в другой день.)"
    "И вот тогда я ухожу из парка и направляюсь домой."
    scene bg kitchen with fade
    "Остаток дня я провела, думая о том, как позвать Дэйва на свидание."
    stop music fadeout 1.0
    scene bg classroom with fade
    "Когда я на следующий день пришла в школу, Дэйва нигде не было видно."
    scene bg kitchen with fade
    "Дома я услышала то, что мне не понравилось."
    play music "audio/two/music/Broken Heart.mp3"
    "По какой-то причине у меня было включено радио, и там упомянули его имя."
    tv "Его тело нашли плывущим по реке."
    tv "...Он был весь избит..."
    tv "...Во что бы он ни был вовлечён, это было определённо что-то опасное."
    "Мой мозг позволял мне слышать только определённые части."
    tv "Мы можем сказать наверняка — это было определённо убийство."
    scene bg park with fade
    "После окончания школы я стала полицейским."
    "Все эти годы я искала улики."
    "Я пыталась выяснить, кто убил Дэйва."
    "Меня сейчас не волнует ничто и никто другой."
    "Вот почему я отталкиваю всех остальных!"
    "После исчезновения Дэйва были и другие парни, которые звали меня на свидание."
    "Но я всем им отказала."
    "Иногда мне кажется, что один из моих коллег проявляет ко мне интерес, но я знаю, что ни к чему не придёт."
    "В конце концов, я любила Дэйва. Я всё ещё люблю Дэйва."
    "Я не успокоюсь... я не буду удовлетворена, пока это дело не будет раскрыто!"
    $ achievement.grant("Dead_Dave")
    "КОНЦОВКА — Кто убил Дэйва?"
    jump twocredits

# Goodbye Route
label saygoodbye:
    play sound "audio/two/sound/voice/female/01-goodbye.wav"
    c surprised "П-пока! Увидимся завтра!"
    show dave shocked with dissolve
    play sound "audio/two/sound/voice/male/Huh_2.wav"
    d "Ты куда-то спешишь?"
    c sad "Вообще-то, нет."
    show dave normal with dissolve
    d "О, отлично."
    c blush "(Он рад, что я... остаюсь?)"
    d "Я везде искал свой блокнот и не могу его найти!"
    stop music fadeout 1.0
    play music "audio/two/music/Pug And Walk.mp3"
    c upset "Твой... блокнот?"
    show dave sad with dissolve
    d "Да, там были всякие важные вещи."
    show dave angry with dissolve
    play sound "audio/two/sound/voice/male/Frustration_2.wav"
    d "О нет! Что если его украли?"
    c sad "Кому вообще нужен чей-то блокнот?"
    show dave cry with dissolve
    d "Там есть кое-что {i}действительно{/i} важное."
    show dave sad with dissolve
    d "Было бы очень плохо, если бы кто-то его забрал."
    show dave normal with dissolve
    d "Так... ты поможешь мне?"

    menu:
        "Помочь ему искать":
            jump helphimlook

        "Пойти домой":
            jump headhome

#Help Him Look#
label helphimlook:
    stop music fadeout 1.0
    c happy "Хорошо. Я помогу."
    show dave normal with dissolve
    d "О, спасибо!"
    show dave happy with dissolve
    d "Я пойду, поищу. Дай знать, если найдёшь."
    hide dave happy with dissolve
    c blush "Х-хорошо."
    play music "audio/two/music/Arukas Load.mp3"
    c upset "(С чего мне вообще начать?)"
    c upset "(И что он имел в виду под тем, что сказал?)"
    c sad "(Этот блокнот правда настолько важен?)"
    c happy "(Ну... что бы там ни было, мне всё равно нужно искать.)"
    c surprised "(О, точно.)"
    c sad "(Я не знаю, с чего начать.)"
    c happy "(Думаю, стоит начать с того, что кажется наиболее логичным.)"

    menu:
        "Обыскать туалет":
            jump searchbathroom

        "Обыскать класс":
            jump searchclassroom

label searchbathroom:
    c happy "(Туалет...!)"
    c sad "(Подожди... разве не странно будет туда зайти?)"
    c blush "(Ну, все уже должны были уйти домой, так что вряд ли кто-то меня там увидит.)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я иду в туалет, убеждаясь, что вокруг никого нет."
    "Похоже, что никто за мной не следит."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "С облегчением вздыхаю и захожу внутрь."
    scene bg bathroom with fade
    c upset "(Здесь так странно...)"
    c sad "(Подожди... если подумать, зачем бы ему брать блокнот сюда?)"
    c upset "Должно быть, я схожу с ума."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Когда я направляюсь к двери, что-то привлекает моё внимание."
    "В одной из кабинок на полу лежит блокнот."
    "Я поднимаю его и вижу, что на нём написано имя Дэйва."
    "Должно быть, это он."
    "Хотя мне интересно... что внутри?"
    "Когда я открываю его, я не верю своим глазам."
    c surprised "(Ч-что это!?)"
    u "О, это плохо."
    play sound "audio/two/sound/voice/female/02-anime gasp.wav"
    c surprised "Прости! Мне не стоило сюда заходить!"
    show dave angry with dissolve
    d "Нет, не это."
    c upset "Что происходит в этом блокноте?"
    stop music fadeout 1.0
    play music "audio/two/music/Discomfort.mp3"
    show dave sad with dissolve
    play sound "audio/two/sound/voice/male/Frustration_1.wav"
    d "Раз ты узнала, мне придётся тебя убить."
    play sound "audio/two/sound/voice/female/02-what.wav"
    c surprised "У-убить?"
    show dave confused with dissolve
    d "И как мне тебя убить?"
    c sad "Тебе не обязательно это делать."
    c upset "Обещаю, что никому не расскажу!"
    show dave angry with dissolve
    play sound "audio/two/sound/voice/male/Clears Throat.wav"
    d "Так дела не делаются там, откуда я родом."
    c surprised "Откуда ты родом...? Как {i}вообще{/i} делаются дела там, откуда ты родом?"
    show dave sad with dissolve
    d "Как долго ты собираешься это тянуть?"
    show dave angry with dissolve
    d "Твоя смерть будет вдвойне мучительнее!"
    c upset "Да ладно... тут всего лишь записи в блокноте."
    c sad "Это же не может быть правдой, да?"
    show dave confused with dissolve
    d "С этими знаниями ты могла бы уничтожить эту планету."
    show dave sad with dissolve
    d "...И мою тоже."
    play sound "audio/two/sound/voice/female/02-anime gasp.wav"
    c surprised "Подожди... так ты-"
    stop music fadeout 1.0
    play music "audio/two/music/Killer Machine.mp3"
    show dave angry with dissolve
    d "Заткнись и умри!"
    "Он достаёт нож и замахивается на меня!"
    "В этот момент я поняла, что он серьёзен."
    hide dave angry with dissolve
    scene bg school hallway with fade
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "К счастью, я успела увернуться и выбежать из туалета."
    c sad "(Кому мне вообще звонить по такому поводу?)"
    c upset "(Никто мне просто не поверит!)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я просто бегу и бегу, пока хватает сил."
    stop music fadeout 1.0
    scene bg library with fade
    "Мне удалось сбежать много лет назад, и благодаря этому я смогла жить спокойной жизнью."
    "К сожалению, из-за этого случая я не смогла вести нормальную школьную жизнь."
    "В итоге я устроилась работать в библиотеку где-то на другом конце света."
    "К счастью, ему так и не удалось меня найти."
    "Не могу сказать, что в восторге от работы, но счета нужно как-то оплачивать."
    play sound "audio/two/sound/pocket sound/dooropen.mp3"
    "О! Похоже, у меня посетитель."
    c happy "Чем могу помочь?"
    show dave happy with dissolve
    play sound "audio/two/sound/voice/male/Ahh_2.wav"
    d "Нашёл тебя~."
    play sound "audio/two/sound/voice/female/03-anime gasp.wav"
    c surprised "О нет."
    $ achievement.grant("Escaped_Death")
    "КОНЦОВКА — Это конец?"
    hide dave happy with dissolve
    jump twocredits

label searchclassroom:
    c happy "(Он, наверное, в одном из классов.)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я иду в пустой класс."
    scene bg classroom with fade
    stop music fadeout 1.0
    play music "audio/two/music/Arukas Load.mp3"
    play sound "audio/two/sound/pocket sound/classroomdoor.mp3"
    c surprised "Ого. Здесь никого нет."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я хожу по комнате, проверяя, нет ли где блокнота."
    "Не могу его найти."
    c sad "Похоже, его здесь нет."
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    u "И здесь нет?"
    c sad "Не могу ничего найти."
    show dave confused with dissolve
    d "Блин, куда же я его задевал?"
    hide dave confused with dissolve
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "И затем он просто уходит."
    "Что с ним такое?"
    "Может, мне повезёт больше в другом классе?"
    play sound "audio/two/sound/pocket sound/classroomdoor.mp3"
    scene bg classroom with fade
    "Я осматриваю другой класс, но, как и ожидалось, ничего не нахожу."
    c upset "И здесь нет."
    c sad "(Может, стоит просто пойти домой?)"
    play sound "audio/two/sound/voice/male/Frustration_1.wav"
    u "О нет, это плохо!"
    c surprised "Что случилось, Дэйв?"
    stop music fadeout 1.0
    play music "audio/two/music/Discomfort.mp3"
    show dave angry with dissolve
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    d "Его украли."
    c surprised "Его... украли?"
    d "Нам нужно свалить отсюда!"
    "И затем он хватает меня за руку и вытаскивает из класса."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    scene bg school hallway with fade
    play sound "audio/two/sound/voice/female/02-what.wav"
    c sad "Ч-что происходит!?"
    show dave nervous with dissolve
    d "Мир в его нынешнем виде может закончиться."
    play sound "audio/two/sound/voice/female/02-why.wav"
    c upset "Ты серьёзно?"
    show dave sad with dissolve
    d "Я абсолютно серьёзен."
    c surprised "То есть, {i}как именно{/i} мир может закончиться?"
    play sound "audio/two/sound/voice/male/Ermm_questionable.wav"
    show dave cry with dissolve
    d "Мне было сказано не допустить, чтобы блокнот попал не в те руки."
    show dave nervous with dissolve
    d "Похоже, мой враг его украл."
    play sound "audio/two/sound/voice/female/03-why.wav"
    c sad "Но... почему?"
    play sound "audio/two/sound/voice/male/Dissapointment_1.wav"
    show dave sad with dissolve
    d "Потому что я даже не с этой планеты."
    show dave nervous with dissolve
    d "И раз мы с тобой разговаривали, ты тоже под прицелом."
    play sound "audio/two/sound/voice/female/01-what.wav"
    c upset "Я вообще ничего не понимаю!"
    show dave normal with dissolve
    d "Давай уйдём отсюда."
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Всё ещё держа меня за руку, он вытаскивает меня наружу."
    scene bg outside school with fade
    show dave sad with dissolve
    d "Мы должны продолжать бежать."
    scene bg park
    stop music fadeout 1.0
    play music "audio/two/music/I'm Home.mp3"
    "Нам удалось сбежать так много лет назад."
    "Потребовалось немало времени, но наши преследователи в конце концов перестали за нами гоняться."
    "Мы смогли вернуться туда, где раньше жили."
    "И самое лучшее — мы теперь помолвлены."
    "Я так рада, что всё получилось."
    show dave happy with dissolve
    d "Готова идти?"
    c happy "Ага."
    $ achievement.grant("Together_AfterTrouble")
    "КОНЦОВКА — Выжили и вернулись"
    hide dave happy with dissolve
    jump twocredits

#Head Home#
label headhome:
    stop music fadeout 1.0
    c sad "Прости, я не могу остаться."
    show dave normal with dissolve
    d "Ничего страшного, если не хочешь помочь."
    play sound "audio/two/sound/voice/female/01-see ya later.wav"
    c happy "Ага... увидимся завтра."
    show dave happy with dissolve
    d "До встречи."
    hide dave with dissolve
    scene bg town day with fade
    play music "audio/two/music/Let's Go To Town.mp3"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я ухожу из школы в город."
    c sad "(Я даже не сказала того, что хотела.)"
    c upset "(Я жалкая.)"
    c happy "(Ладно. Я могу попробовать снова завтра, да?)"
    c happy "(Так что волноваться не о чем!)"
    "Пока я иду, что-то начинает казаться мне... странным."
    c surprised "(Что это за странное чувство?)"
    stop music fadeout 1.0
    play music "audio/two/music/Discomfort.mp3"
    "Ощущение, что за мной следят."
    c sad "(Мне страшно. Что мне делать?)"

menu:

    "Посмотреть, кто следит":
        jump seewhoisfollowing

    "Спрятаться":
        jump hidefromstalker

label seewhoisfollowing:
    c upset "(Ладно... мне это не нравится.)"
    play sound "audio/two/sound/voice/female/01-anime gasp.wav"
    c surprised "Получай!"
    "Я разворачиваюсь и бью кого-то ногой."
    play sound "audio/two/sound/voice/male/Take Impact_1.wav"
    u "...Ох!"
    stop music fadeout 1.0
    "Стоп. Этот голос кажется знакомым."
    "Медленно поднимаясь с земли, я вижу Дэйва."
    play music "audio/two/music/Junk Place.mp3"
    c surprised "Дэйв!?"
    show dave shocked with dissolve
    play sound "audio/two/sound/voice/male/Frustration_1.wav"
    d "Это было больно, знаешь ли."
    c upset "Почему ты за мной идёшь?"
    play sound "audio/two/sound/voice/male/Umm_1.wav"
    show dave flustered with dissolve
    d "Я беспокоился о тебе."
    c blush "Ты беспокоился... обо мне?"
    show dave nervous with dissolve
    d "Да, мало ли на каких извращенцев можно наткнуться здесь."
    c sad "То, что ты идёшь за мной, само по себе жутко."
    show dave sad with dissolve
    d "Прости."
    play sound "audio/two/sound/voice/female/01-thank you.wav"
    c happy "Но я рада, что тебе не всё равно."
    c surprised "Но почему?"
    show dave flustered with dissolve
    d "Ну, правда в том, что... ты мне всегда нравилась."
    play sound "audio/two/sound/voice/female/01-anime gasp.wav"
    c blush "Т-тебе нравилась?"
    show dave normal with dissolve
    d "Так ты будешь со мной встречаться?"
    c happy "...Да."
    hide dave normal with dissolve
    scene bg park with fade
    "И вот так мы начали встречаться."
    "С ним рядом мои дни стали намного счастливее."
    "Я хочу, чтобы это чувство длилось вечно."
    "Пожалуйста, Боже. Не забирай это у меня."
    $ achievement.grant("Dave_Confesses")
    "КОНЦОВКА — Пусть это продлится"
    jump twocredits

label hidefromstalker:
    c sad "(Мне нужно где-то спрятаться!)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я бегаю по всему городу в поисках укрытия."
    scene bg park with fade
    "Бег приводит меня в парк."
    c happy "Здесь я должна быть в безопасности."
    play sound "audio/two/sound/voice/male/Frustration_2.wav"
    u "Почему ты убегаешь?"
    c surprised "Держись от меня подальше!"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я убегаю от того, кто гнался за мной."
    scene bg children park with fade
    c sad "(Я правда оторвалась?)"
    "Я осматриваюсь и вижу, что подозрительная фигура всё ещё идёт за мной."
    play sound "audio/two/sound/voice/female/02-anime gasp.wav"
    c surprised "(Всё ещё!?)"
    play sound "audio/two/sound/pocket sound/footstep-stone.mp3"
    "Я снова начинаю бежать."
    "Бегу так быстро, как только могу, чтобы оторваться от этого маньяка."
    scene bg town day with fade
    c upset "Куда мне идти!?"
    "Я осматриваюсь и забегаю в ближайшее здание."
    stop music fadeout 1.0
    scene bg cafe with fade
    c sad "(Похоже, здесь никого нет."
    "С облегчением вздыхаю."
    "Через несколько минут я собираюсь выйти, и-"
    scene bg cafe fire
    #play music "audio/two/music/Killer Machine.mp3"
    play music "audio/two/sound/pocket sound/fire1.wav"
    # $renpy.music.register_channel("fire1", "sfx", True)
    # #play sound "audio/two/sound/pocket sound/fire1.wav"
    # $renpy.sound.play("audio/two/sound/pocket sound/fire1.wav", loop=True)
    play sound "audio/two/sound/voice/female/03-anime gasp.wav"
    "ВСЁ ГОРИТ!!!"
    c surprised "Почему всё горит!?"
    "Я смотрю в окно и вижу, что Дэйв зловеще смеётся."
    c surprised "(Он что, всё это время пытался меня убить?"
    c sad "(Но зачем ему это?)"
    "Оглядываясь, понимаю, что все выходы закрыты."
    c surprised "Выбраться невозможно!"
    "И вот так я провела остаток своей жалкой жизни."
    $ achievement.grant("Hot_Death")
    "КОНЦОВКА — Тут жарковато?"
    jump twocredits

# Game End Credits

label twocredits:

    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/TWOCredits.webm", delay=102, loops=0, stop_music=True)

return
