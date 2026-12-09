# Работы

Из этого файла собираются карточки работ: на странице «Работы», страницах тегов и в меню.
Правьте текст после двоеточия. Пустую строку можно удалить. Порядок работ в файле не важен:
сначала идут экспонаты проектов, потом остальные, новые выше.

- **Название**, **Что это**, **Год**: подпись под карточкой.
- **Что делаем**, **Для кого**: теги через запятую (коды: interactive, video, mapping, event-graphics, websites, product-design;
  museums, exhibitions, stand-builders, regions, events, developers, industry, film).
- **Описание**: для крупной карточки. Начинаем с вопроса.
- **Где и когда**: строка под описанием крупной карточки. Если пусто, пишется год.
- Обложки у работы одни на весь сайт: **Обложка крупной** (широкая, для крупных карточек и главной) и **Картинка** (маленькая, для плитки).
  Маленькую делаем из крупной: та же картинка, сверху и снизу черные поля. Если крупной нет, крупная карточка берет маленькую.
  **Превью**: ролик плитки при наведении. **Превью, кадр**: «справа» или «слева», если в плитке нужна не середина широкого ролика. **Картинка, телефон**: кадр крупной карточки на телефоне (вертикальный).
- **Крупное видео**, **Крупное видео, телефон**: для крупной карточки (1280 × 720 и 720 × 900). «Крупное видео, телефон: нет»: на телефоне только картинка, без ролика.
  Если рядом с роликом `x.mp4` лежат `x-720.mp4` и `x-1920.mp4`, сайт сам берет размер под экран (подробно в `STRUCTURE.md`, раздел «Медиа»).
  Только «Крупное видео, телефон» без «Крупного видео» (и «Превью только в плитке: да»): ролик в крупной карточке только на телефоне,
  на компьютере — обложка. Для мягкой съемки, которая на большом экране выглядит плохо (Эталон, Город образования).
- **Ссылка**: куда ведет карточка. **Обзор**: полный ролик, если своей страницы нет.
- **Награда**: серой строкой под названием крупной карточки. **Фон: черный**: крупная карточка на черном.
- **Скрыть: да**: работа есть, но пока не показываем.
- **Группа**: пусто — обычная работа; «крупный клиент» — непрофильная работа для крупной компании, идет после профильных; «архив» — старое и непрофильное, в самом конце.

## stol
Название: Достопримечательности Хакасии
Проект: khakasia
Что это: Интерактивный стол
Год: 2023
Что делаем: interactive, video
Для кого: museums, exhibitions, regions
Описание: Что, если столешница станет пультом? Посетитель поворачивает ее и совмещает метку места с указателем: на экране появляются карта и ролик о достопримечательности.
Где и когда: Стенд Республики Хакасия, выставка «Россия» на ВДНХ, 2023
Картинка: fresh/media/khakasy-render.webp
Превью: fresh/media/stol-montage.mp4
Картинка, телефон: fresh/media/khakasy-render-m.webp
Крупное видео: fresh/media/stol-montage.mp4
Крупное видео, телефон: fresh/media/stol-montage-m.mp4
Ссылка: works/khakasia/stol/

## mengiry
Название: Менгиры Хакасии
Проект: khakasia
Что это: Игра на сенсорном экране
Год: 2023
Что делаем: interactive
Для кого: museums, exhibitions, regions
Описание: Как оживить каменное изваяние? Посетитель собирает его изображение на сенсорном экране, а когда головоломка решена, на макете менгира загорается подсветка.
Где и когда: Стенд Республики Хакасия, выставка «Россия» на ВДНХ, 2023
Картинка: fresh/media/mengiry-render.webp
Превью: fresh/media/mengiry-montage.mp4
Картинка, телефон: fresh/media/mengiry-render-m.webp
Крупное видео: fresh/media/mengiry-montage.mp4
Крупное видео, телефон: fresh/media/mengiry-montage-m.mp4
Ссылка: works/khakasia/#mengiry

## dostizheniya
Название: Достижения Хакасии
Проект: khakasia
Что это: Стол с распознаванием фишек
Год: 2023
Что делаем: interactive, video
Для кого: exhibitions, regions
Описание: Как рассказать о достижениях республики без длинных текстов? Посетитель ставит фишку на карту, и чем ближе она к нужному месту, тем зеленее подсветка.
Где и когда: Стенд Республики Хакасия, выставка «Россия» на ВДНХ, 2023
Картинка: cases/khakasia/media/displax-dostizheniya-khakasii.jpg
Ссылка: works/khakasia/#dostizheniya

## shturval
Название: Штурвал
Проект: khersones
Что это: Корабельный симулятор
Год: 2025
Что делаем: interactive, video
Для кого: museums, exhibitions, regions
Описание: Как почувствовать себя капитаном? Посетитель ведет парусник к выбранному месту, вращая настоящий штурвал, а ветер и волны сбивают его с курса. В конце рассказ о месте и оценка точности.
Где и когда: Зал Черноморского флота, музей «Новый Херсонес», 2025
Картинка: fresh/media/shturval-render.webp
Превью: fresh/media/shturval-card.mp4
Картинка, телефон: fresh/media/shturval-render-m.webp
Крупное видео: fresh/media/shturval-render.mp4
Крупное видео, телефон: fresh/media/shturval-render-m.mp4
Ссылка: works/khersones/#shturval
Обзор: Video/03_Chersonesus_Wheel.mp4

## skanery
Название: Сканеры кораблей
Проект: khersones
Что это: Три подвижных экрана над чертежами
Год: 2025
Что делаем: interactive, video
Для кого: museums, exhibitions, developers
Описание: Как заглянуть внутрь корабля на чертеже? Посетитель двигает экран по направляющим к чертежу, и на нем оживает 3D-модель корабля с его данными. Три сканера в одном стиле: «Парусный флот», «Броненосный и разнородный флот» и «Подводный флот».
Где и когда: Зал Черноморского флота, музей «Новый Херсонес», 2025
Картинка: fresh/media/scanner-render.webp
Превью: fresh/media/scanner-montage.mp4
Картинка, телефон: fresh/media/scanner-render-m.webp
Крупное видео: fresh/media/scanner-montage.mp4
Крупное видео, телефон: fresh/media/scanner-montage-m.mp4
Ссылка: works/khersones/#skanery
Обзор: Video/04_Chersonesus_Scanners.mp4

## timeline
Название: Таймлайн
Проект: khersones
Что это: История флота на сенсорном экране
Год: 2025
Что делаем: interactive
Для кого: museums
Описание: Как уместить историю флота от Петра I до наших дней на одном экране? Важные даты завязаны узелками на канате: посетитель прокручивает канат, нажимает на узел, и раскрывается свиток с рассказом о событии.
Где и когда: Зал Черноморского флота, музей «Новый Херсонес», 2025
Картинка: fresh/media/timeline.webp
Превью: fresh/media/timeline-card.mp4
Обложка крупной: fresh/media/timeline-big.webp
Картинка, телефон: fresh/media/timeline-big-m.webp
Крупное видео: fresh/media/timeline-big.mp4
Крупное видео, телефон: нет
Ссылка: works/khersones/#timeline
Обзор: Video/06_Chersonesus_Timeline.mp4

## sborka
Название: Сборка кораблей
Проект: khersones
Что это: Игра на сенсорном экране
Год: 2025
Что делаем: interactive, video
Для кого: museums
Описание: Как узнать корабль по чертежу? Посетитель выбирает один из пяти кораблей и расставляет на чертеже недостающие детали. Когда все на месте, появляется 3D-модель корабля и рассказ о нем.
Где и когда: Зал Черноморского флота, музей «Новый Херсонес», 2025
Картинка: fresh/media/shipbuild.webp
Превью: fresh/media/shipbuild-card.mp4
Обложка крупной: fresh/media/shipbuild-big.webp
Картинка, телефон: fresh/media/shipbuild-big-m.webp
Крупное видео: fresh/media/shipbuild-big.mp4
Крупное видео, телефон: нет
Ссылка: works/khersones/#sborka
Обзор: Video/07_Chersonesus_Shipbuilding.mp4

## strana-sveta
Название: Страна Света-2025
Что это: Мэппинг на фасаде, третье место
Год: 2025
Что делаем: mapping, video
Для кого: events, regions
Описание: Мэппинг на фасаде в Санкт-Петербурге перед тысячами зрителей. Рассказали легенды села Устье под Вологдой.
Где и когда: Конкурс современного медиаискусства «Страна Света-2025» при поддержке ПФКИ
Награда: Третье место
Фон: черный
Картинка: fresh/media/strana-storm-tile.webp
Обложка крупной: fresh/media/strana-storm.webp
Картинка, телефон: fresh/media/strana-storm-m.webp
Превью: fresh/media/strana-tile.mp4
Крупное видео: fresh/media/strana-loop.mp4
Крупное видео, телефон: fresh/media/strana-loop-m.mp4
Ссылка: works/strana-sveta/
Обзор: Video/strana-sveta-2025.mp4

## counter
Название: Счетчик подписчиков YouTube
Что это: Советский электросчетчик, который считает подписчиков нашего канала
Год: 2026
Что делаем: product-design
Описание: Можно ли научить советский электросчетчик считать подписчиков? Мы оставили родные корпус, диск и барабаны, заменили передачу двумя моторами и подключили контроллер по Wi-Fi.
Где и когда: Собственный проект студии, 2026
Картинка: fresh/media/archive/counter.jpg
Обложка крупной: fresh/media/archive/counter-big.jpg
Картинка, телефон: fresh/media/archive/counter-m.webp
Превью: fresh/media/archive/counter-big.mp4
Крупное видео: fresh/media/archive/counter-big.mp4
Крупное видео, телефон: fresh/media/archive/counter-big-m.mp4
Ссылка: works/counter/

## referus
Название: Реферус
Что это: Игра для стенда «Арнест-Юнирус» на Иннопроме
Год: 2025
Что делаем: interactive
Для кого: exhibitions, industry, stand-builders
Описание: Как за минуту у стенда объяснить систему, в которой крупная компания создает продукты? Игра-лабиринт про систему «Реферус»: посетитель ведет фишку, а фишка движется плавно, без рывков, даже когда ее резко тянут пальцем.
Где и когда: Стенд «Арнест-Юнирус», «Иннопром», 2025
Картинка: fresh/media/archive/referus.jpg
Превью: fresh/media/archive/referus-preview.mp4
Крупное видео: fresh/media/archive/referus-big.mp4
Крупное видео, телефон: fresh/media/archive/referus-big-m.mp4
Ссылка: works/referus/

## etalon
Название: Эталон
Что это: Видеоролики и интерактивный тест для тачскрина
Год: 2023
Что делаем: video, interactive
Для кого: developers, exhibitions, stand-builders
Описание: Как показать жилые комплексы на выставке? Посетитель проходит тест на тачскрине, программа подбирает ему квартиру и присылает результат на почту. В окнах-экранах фасада идут сценки из жизни квартиры.
Где и когда: Стенд «Эталона», форум 100+ TechnoBuild, 2023
Картинка: fresh/media/archive/etalon.jpg
Превью: fresh/media/archive/etalon-preview.mp4
Обложка крупной: fresh/media/archive/etalon-big.jpg
Картинка, телефон: fresh/media/archive/etalon-m.jpg
Превью только в плитке: да
Крупное видео, телефон: fresh/media/archive/etalon-big-m.mp4
Ссылка: works/etalon/

## yantarny
Название: Иммерсивная комната
Что это: Видео для «Янтарного комбината», AmberForum
Год: 2023
Что делаем: video
Для кого: events, exhibitions, museums
Описание: Как показать янтарь целой вселенной? Космическая прогулка для «Янтарного комбината»: графическая концепция, 3D-анимация и ролики для трех экранов.
Где и когда: «Янтарный комбинат», 2023
Картинка: fresh/media/archive/yantarny.jpg
Превью: fresh/media/archive/yantarny-preview.mp4
Крупное видео: fresh/media/archive/yantarny-big.mp4
Крупное видео, телефон: fresh/media/archive/yantarny-big-m.mp4
Ссылка: works/yantarny/

## premiarb
Название: Премия РБ
Что это: Графика для нескольких экранов на церемонии
Год: 2023
Что делаем: event-graphics, video
Для кого: events
Описание: Как поддержать представление на сцене графикой? Видео для трех пятиметровых экранов: анимация символики премии, 3D-лица и ролики для всех номинаций.
Где и когда: 
Картинка: fresh/media/archive/premiarb.jpg
Обложка крупной: fresh/media/archive/premiarb-big.webp
Картинка, телефон: fresh/media/archive/premiarb-big-m.webp
Превью: fresh/media/archive/premiarb-preview.mp4
Крупное видео: fresh/media/archive/premiarb-big.mp4
Крупное видео, телефон: fresh/media/archive/premiarb-big-m.mp4
Ссылка: works/premiarb/

## hbo
Название: Игры Уолл-стрит<br>HBO Max
Что это: Вступительная заставка к документальному сериалу
Год: 2022
Что делаем: video
Для кого: film
Описание: Как за минуту объяснить, как работает фондовый рынок? Вступительная 3D-заставка к документальному сериалу о флешмобе вокруг акций GameStop.
Где и когда: 
Картинка: fresh/media/archive/hbo.jpg
Превью: fresh/media/archive/hbo-preview.mp4
Крупное видео: fresh/media/archive/hbo-big.mp4
Крупное видео, телефон: fresh/media/archive/hbo-big-m.mp4
Ссылка: works/hbo/

## rosnano
Название: Роснано
Что это: 3D-ролики и тачскрин для стенда
Год: 2021
Что делаем: video, interactive
Для кого: exhibitions, industry, stand-builders
Описание: Как связать разные технологии в одну историю? С тач-панели на большом круглом экране запускаются 3D-ролики, связанные в одну историю, и анимация логотипов партнеров.
Где и когда: 
Картинка: fresh/media/archive/rosnano.jpg
Превью: fresh/media/archive/rosnano-preview.mp4
Обложка крупной: fresh/media/archive/rosnano-big.jpg
Крупное видео: fresh/media/archive/rosnano-big.mp4
Крупное видео, телефон: fresh/media/archive/rosnano-big-m.mp4
Ссылка: works/rosnano/

## nanolek
Название: Нанолек
Что это: Сайт для производителя вакцин
Год: 2021
Что делаем: websites, video
Для кого: industry
Описание: Как показать лекарства аккуратно и понятно? Сайт фармацевтической компании «Нанолек» с 3D-моделями всех препаратов.
Где и когда: 
Картинка: fresh/media/archive/nanolek.jpg
Превью: fresh/media/archive/nanolek-preview.mp4
Превью, кадр: справа
Обложка крупной: fresh/media/archive/nanolek-big.jpg
Ссылка: works/nanolek/

## zebralog
Название: Зебра логистикс
Что это: Сайт с 3D-роликами
Год: 2021
Что делаем: websites, video
Для кого: industry
Описание: Как рассказать о логистике без скучных схем? Сайт с двумя анимированными 3D-роликами и иллюстрациями, собранными в одну историю.
Где и когда: 
Картинка: fresh/media/archive/zebralog.jpg
Превью: fresh/media/archive/zebralog-preview.mp4
Обложка крупной: fresh/media/archive/zebralog-big.jpg
Превью только в плитке: да
Ссылка: works/zebralog/

## donstroy
Название: Донстрой
Что это: Интерфейс тач-панели для стенда
Год: 2019
Что делаем: interactive
Для кого: developers, exhibitions, stand-builders
Описание: Как сделать тачскрин частью стиля стенда? Посетитель находит жилой комплекс на карте и листает подробности и буклеты в интерфейсе в стиле Мондриана.
Где и когда: 
Картинка: fresh/media/archive/donstroy.jpg
Превью: fresh/media/archive/donstroy-preview.mp4
Крупное видео: fresh/media/archive/donstroy-big.mp4
Крупное видео, телефон: fresh/media/archive/donstroy-big-m.mp4
Ссылка: works/donstroy/

## gorodobrazovaniya
Название: Город образования
Что это: Видео и интерактивное расписание для стенда форума
Год: 2019
Что делаем: video, interactive
Для кого: events, regions, stand-builders
Описание: Как управлять экраном стенда и вовремя обновлять расписание? Посетитель смотрит расписание форума на экране, а организаторы обновляют его удаленно. Видеопрезентацию запускают с управляющего тачскрина.
Где и когда: Форум «Город образования», ВДНХ, 2019
Картинка: fresh/media/archive/gorodobrazovaniya.jpg
Превью: fresh/media/archive/gorodobrazovaniya-preview.mp4
Обложка крупной: fresh/media/archive/gorodobrazovaniya-big.jpg
Картинка, телефон: fresh/media/archive/gorodobrazovaniya-m.jpg
Превью только в плитке: да
Крупное видео, телефон: fresh/media/archive/gorodobrazovaniya-big-m.mp4
Ссылка: works/gorodobrazovaniya/

## cyberbug
Название: CyberBug
Что это: Наборы для обучения пайке: продукт, упаковка, лендинг
Год: 2019
Что делаем: product-design, websites
Описание: Как сделать пайку интересной? Серия наборов для «Амперки» в киберпанк-стилистике: дизайн печатных плат, упаковки и лендинг.
Где и когда: 
Картинка: fresh/media/archive/cyberbug.jpg
Обложка крупной: fresh/media/archive/cyberbug-big.jpg
Превью: fresh/media/archive/cyberbug-preview.mp4
Превью только в плитке: да
Ссылка: works/cyberbug/

## rosatom
Название: Росатом
Что это: Анимационный ролик для конкурса «Миллион Росатома»
Год: 2018
Что делаем: video
Для кого: industry, events
Описание: Как объяснить конкурс простыми словами? Анимационный ролик о конкурсе «Миллион Росатома» для городских экранов.
Где и когда: 
Картинка: fresh/media/archive/rosatom.jpg
Превью: fresh/media/archive/rosatom-preview.mp4
Крупное видео: fresh/media/archive/rosatom-big.mp4
Крупное видео, телефон: fresh/media/archive/rosatom-big-m.mp4
Ссылка: works/rosatom/

## carrera
Название: Carrera y Carrera
Что это: Конкурсная концепция линии украшений
Год: 2017
Что делаем: product-design
Описание: Как перенести карту Испании в украшения? Конкурсная концепция линии Aqua: украшения по очертаниям рек и озер Испании.
Где и когда: Конкурсная концепция, 2017
Картинка: fresh/media/archive/carrera.jpg
Превью: fresh/media/archive/carrera-preview.mp4
Крупное видео: fresh/media/archive/carrera-big.mp4
Крупное видео, телефон: fresh/media/archive/carrera-big-m.mp4
Ссылка: works/carrera/
Группа: архив

## artmonta
Название: Артмонта
Что это: Сайт с 3D-анимацией технологий стендов
Год: 2023
Что делаем: websites, video
Для кого: stand-builders
Описание: Как показать технологии застройки стендов? Сайт выставочной компании с футуристической 3D-анимацией.
Где и когда: 
Картинка: fresh/media/archive/artmonta.jpg
Превью: fresh/media/archive/artmonta-preview.mp4
Крупное видео: fresh/media/archive/artmonta-big.mp4
Крупное видео, телефон: fresh/media/archive/artmonta-big-m.mp4
Ссылка: works/artmonta/

## modul
Название: Модуль
Что это: Видео для стенда на TransRussia
Год: 2020
Что делаем: video
Для кого: exhibitions, industry
Описание: Как рассказать о логистической компании за минуту? Ролики для двух экранов стенда: анимированные показатели года и съемка нестандартных перевозок.
Где и когда: 
Картинка: fresh/media/archive/modul.jpg
Обложка крупной: fresh/media/archive/modul-big.jpg
Ссылка: works/modul/

## rostec-skolkovo
Название: Ростех на «Открытых инновациях»
Что это: Видео для стенда
Год: 2018
Что делаем: video
Для кого: exhibitions, industry, stand-builders
Описание: Как оформить экраны разной формы в одном стиле? Видеозаставки для стенда «Ростеха» в Сколково: основной экран и боковые панели из мониторов под углом.
Где и когда: 
Картинка: fresh/media/archive/rostec-skolkovo.jpg
Обложка крупной: fresh/media/archive/rostec-skolkovo-big.jpg
Ссылка: works/rostec-skolkovo/

## innopolis
Название: Иннополис
Что это: Сайт для привлечения жителей
Год: 2021
Что делаем: websites
Для кого: regions
Описание: Как уговорить человека переехать в новый город? Сайт для кампании Иннополиса: три языка, анимация и обновления по ходу кампании.
Где и когда: 
Картинка: fresh/media/archive/innopolis.jpg
Обложка крупной: fresh/media/archive/innopolis-big.jpg
Ссылка: works/innopolis/

## yantarny-2019
Название: Стенд «Янтарного комбината»
Что это: Тачскрин и видео, Янтарный форум
Год: 2019
Что делаем: interactive, video
Для кого: exhibitions, industry
Описание: Как рассказать о добыче янтаря на одном стенде? Посетитель листает на тачскрине презентацию комбината по разделам, а на главном экране идет видео о добыче и обработке янтаря.
Где и когда: 
Картинка: fresh/media/archive/yantarny-2019.jpg
Обложка крупной: fresh/media/archive/yantarny-2019-big.jpg
Картинка, телефон: fresh/media/archive/yantarny-2019-m.jpg
Ссылка: works/yantarny-2019/

## fosagro
Название: ФосАгро на ПМЭФ
Что это: 3D-ролики для конференц-зоны
Год: 2021
Что делаем: video
Для кого: exhibitions, industry
Описание: Что показать на экране, пока подписывают договор? 3D-ролики, в которых логотипы «ФосАгро» и партнера собираются вместе.
Где и когда: 
Картинка: fresh/media/archive/fosagro.jpg
Обложка крупной: fresh/media/archive/fosagro-big.jpg
Ссылка: works/fosagro/

## tradicii
Название: Традиции и современность
Что это: Видео и описания экспонатов
Год: 2019
Что делаем: video, websites
Для кого: exhibitions, museums
Описание: Как рассказать о каждом украшении, если на подпись нет места? Описания экспонатов по QR-коду на нескольких языках и ролик для входа на выставку.
Где и когда: 
Картинка: fresh/media/archive/tradicii.jpg
Обложка крупной: fresh/media/archive/tradicii-big.jpg
Ссылка: works/tradicii/

## ator
Название: Ator Travel Awards
Что это: Видеозаставки для премии
Год: 2018
Что делаем: event-graphics, video
Для кого: events
Описание: Как оформить два мероприятия на одной сцене? Видеозаставки для премии Ator Travel Awards и конкурса IT-решений в туризме.
Где и когда: 
Картинка: fresh/media/archive/ator.jpg
Обложка крупной: fresh/media/archive/ator-big.jpg
Ссылка: works/ator/

## arzamas
Название: Кинотеатр Arzamas
Что это: Оформление телепрограммы
Год: 2018
Что делаем: video
Для кого: film
Описание: Как оформить разговор о старом кино? Графика и сетка для титров программы «Кинотеатр Arzamas» на ТВ-3.
Где и когда: 
Картинка: fresh/media/archive/arzamas.jpg
Обложка крупной: fresh/media/archive/arzamas-big.jpg
Ссылка: works/arzamas/

## rusal-report-2017
Название: Годовой отчет «Русала» за 2017 год
Что это: Годовой отчет за 2017 год
Год: 2018
Что делаем: annual-reports
Для кого: industry
Описание: Как рассказать о новой технологии производства алюминия? Годовой отчет «Русала» с 3D-изображениями будущего, в котором алюминий повсюду.
Где и когда: 
Картинка: fresh/media/archive/rusal-report-2017.jpg
Обложка крупной: fresh/media/archive/rusal-report-2017-big.jpg
Ссылка: works/rusal-report-2017/
Группа: крупный клиент

## rusal-stand
Название: Стенд «Русала» в Дюссельдорфе
Что это: Оформление стенда
Год: 2018
Что делаем: spaces
Для кого: exhibitions, industry
Описание: Как перенести картинки из отчета на стенд? Оформление стенда «Русала» на выставке Aluminium: 3D-сцены из годового отчета, переделанные под панели.
Где и когда: 
Картинка: fresh/media/archive/rusal-stand.jpg
Обложка крупной: fresh/media/archive/rusal-stand-big.jpg
Ссылка: works/rusal-stand/
Группа: крупный клиент

## rusal-future
Название: Мир будущего для «Русала»
Что это: Концепция и 3D-изображения
Год: 2019
Что делаем: product-design
Для кого: industry
Описание: Каким будет мир из алюминия? Десять 3D-изображений для «Русала»: мода, мини-фермы, интерьер, скульптура и транспорт будущего.
Где и когда: 
Картинка: fresh/media/archive/rusal-future.jpg
Обложка крупной: fresh/media/archive/rusal-future-big.jpg
Ссылка: works/rusal-future/
Группа: крупный клиент

## rostec-report-2014
Название: Годовой отчет «Ростеха» за 2014 год
Что это: Годовой отчет за 2014 год
Год: 2015
Что делаем: annual-reports
Для кого: industry
Описание: Может ли отчет задать стиль всей корпорации? Срезанный угол из отчета «Ростеха» за 2014 год стал визуальным стилем компании на следующий год.
Где и когда: 
Картинка: fresh/media/archive/rostec-report-2014.jpg
Обложка крупной: fresh/media/archive/rostec-report-2014-big.jpg
Ссылка: works/rostec-report-2014/
Группа: крупный клиент

## rostec-report-2015
Название: Годовой отчет «Ростеха» за 2015 год
Что это: Годовой отчет за 2015 год
Год: 2016
Что делаем: annual-reports
Для кого: industry
Описание: Как провести одну линию через весь отчет? Красная линия «Ростеха» на коробке, обложке и страницах отчета за 2015 год.
Где и когда: 
Картинка: fresh/media/archive/rostec-report-2015.jpg
Обложка крупной: fresh/media/archive/rostec-report-2015-big.jpg
Ссылка: works/rostec-report-2015/
Награда: Победитель РА «Эксперт»
Группа: крупный клиент

## kret-report
Название: Годовой отчет КРЭТ за 2014 год
Что это: Годовой отчет за 2014 год
Год: 2015
Что делаем: annual-reports
Для кого: industry
Описание: Как показать технику, которую не видно? Отчет КРЭТ, где самолеты и системы нарисованы точками, как на экране радара.
Где и когда: 
Картинка: fresh/media/archive/kret-report.jpg
Обложка крупной: fresh/media/archive/kret-report-big.jpg
Ссылка: works/kret-report/
Группа: крупный клиент

## tamozhennaya-karta
Название: Офис «Таможенной карты»
Что это: Оформление офиса
Год: 2021
Что делаем: spaces
Для кого: 
Описание: Как показать сотрудникам, что компания изменилась? Оформление офиса «Таможенной карты» после ребрендинга: постеры во всю стену и 3D-персонаж.
Где и когда: 
Картинка: fresh/media/archive/tamozhennaya-karta.jpg
Обложка крупной: fresh/media/archive/tamozhennaya-karta-big.jpg
Ссылка: works/tamozhennaya-karta/
Группа: архив

## eurocement
Название: Форма для «Евроцемента»
Что это: Спортивная форма для спартакиады
Год: 2015
Что делаем: product-design
Для кого: 
Описание: Как различить 12 команд в одних корпоративных цветах? Форма для спартакиады «Евроцемента» с животными из гербов областей, где стоят заводы.
Где и когда: 
Картинка: fresh/media/archive/eurocement.jpg
Обложка крупной: fresh/media/archive/eurocement-big.jpg
Ссылка: works/eurocement/
Группа: архив

## lafargeholcim
Название: Шкатулка добрых дел
Что это: Новогодняя упаковка
Год: 2018
Что делаем: product-design
Для кого: 
Описание: Как поздравить партнеров, если вместо подарков благотворительность? Коробка конфет с QR-кодом, по которому открывается ролик о добрых делах компании.
Где и когда: 
Картинка: fresh/media/archive/lafargeholcim.jpg
Обложка крупной: fresh/media/archive/lafargeholcim-big.jpg
Ссылка: works/lafargeholcim/
Группа: архив
